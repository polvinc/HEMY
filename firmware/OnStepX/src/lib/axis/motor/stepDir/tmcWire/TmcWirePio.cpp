// HEMY: the wire to each TMC2209 on the RP2040, moved by the PIO of the chip. See TmcWire.h and tmc_wire.pio

#include "TmcWire.h"

#if defined(HEMY_TMC_WIRE) && defined(STEP_DIR_TMC_UART_PRESENT) && defined(ARDUINO_ARCH_RP2040)

#include <hardware/pio.h>
#include <hardware/dma.h>
#include <hardware/timer.h>
#include "TmcFrame.h"
#include "tmc_wire.pio.h"

static PIO block = NULL;
static int machine[2] = {-1, -1};
static int channel = -1;

bool tmcWireBegin(uint8_t axisNumber, int16_t pin) {
  if (axisNumber < 1 || axisNumber > 2) return false;
  static int offset = -1;
  if (offset < 0) {
    block = pio0;
    if (!pio_can_add_program(block, &tmc_wire_program)) block = pio1;
    if (!pio_can_add_program(block, &tmc_wire_program)) return false;
    offset = pio_add_program(block, &tmc_wire_program);
    channel = dma_claim_unused_channel(false);
  }
  int sm = pio_claim_unused_sm(block, false);
  if (sm < 0 || channel < 0) return false;

  pio_sm_config c = tmc_wire_program_get_default_config(offset);
  sm_config_set_out_pins(&c, pin, 1);
  sm_config_set_set_pins(&c, pin, 1);
  sm_config_set_in_pins(&c, pin);
  sm_config_set_out_shift(&c, true, true, 32);
  sm_config_set_in_shift(&c, true, true, 32);
  sm_config_set_clkdiv(&c, (float)clock_get_hz(clk_sys)/2000000.0F);
  // high before it becomes an output: the driver must not see a start bit
  pio_sm_set_pins_with_mask(block, sm, 1u << pin, 1u << pin);
  pio_sm_set_consecutive_pindirs(block, sm, pin, 1, true);
  pio_gpio_init(block, pin);
  pio_sm_init(block, sm, offset, &c);
  pio_sm_set_enabled(block, sm, true);
  machine[axisNumber - 1] = sm;
  return true;
}

bool tmcWireTransfer(uint8_t axisNumber, const uint32_t *words, int count, uint32_t *samples) {
  if (axisNumber < 1 || axisNumber > 2) return false;
  int sm = machine[axisNumber - 1];
  if (sm < 0) return false;

  if (samples != NULL) {
    pio_sm_clear_fifos(block, sm);
    dma_channel_config d = dma_channel_get_default_config(channel);
    channel_config_set_transfer_data_size(&d, DMA_SIZE_32);
    channel_config_set_read_increment(&d, false);
    channel_config_set_write_increment(&d, true);
    channel_config_set_dreq(&d, pio_get_dreq(block, sm, false));
    dma_channel_configure(channel, &d, samples, &block->rxf[sm], TMC_WIRE_SAMPLES/32, true);
  }

  // all of it fits into the four places in front of the PIO
  uint32_t last = samples != NULL ? TMC_WIRE_SAMPLES - 1 : 0;
  pio_sm_put(block, sm, last << 16 | (count*32 - 1));
  for (int i = 0; i < count; i++) pio_sm_put(block, sm, words[i]);

  // the PIO waits for its next message: all is over
  uint32_t stall = 1u << (PIO_FDEBUG_TXSTALL_LSB + sm);
  block->fdebug = stall;
  uint32_t start = time_us_32();
  while (!(block->fdebug & stall)) {
    if (time_us_32() - start > 5000) { if (samples != NULL) dma_channel_abort(channel); return false; }
  }
  if (samples != NULL && dma_channel_is_busy(channel)) {
    while (dma_channel_is_busy(channel)) if (time_us_32() - start > 5000) { dma_channel_abort(channel); return false; }
  }
  return true;
}

#endif
