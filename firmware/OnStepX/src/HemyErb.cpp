// HEMY v2.1 with the board FYSETC ERB V2.0, see HemyErb.h
#include "Common.h"

#if HEMY_ERB == ON

#include "lib/brake/Brake.h"

#include "lib/nv/NV.h"
bool hemyReversed(uint8_t axis) {
  uint8_t direction = nv.readUC(NV_HEMY_DIRECTION);
  return (direction & 0xF0) == HEMY_DIRECTION_MARK && (direction >> (axis - 1) & 1);
}

volatile bool hemyFast[2] = {false, false};
volatile bool hemyStepsHeld = false;

#ifdef ARDUINO_ARCH_RP2040
  #ifndef USE_TINYUSB
    #error "HEMY on the ERB needs two USB ports. In the Arduino IDE choose Tools > USB Stack > Adafruit TinyUSB."
  #endif
  #include <Adafruit_TinyUSB.h>
  #if CFG_TUD_CDC < 2
    #error "HEMY on the ERB needs two USB ports: CFG_TUD_CDC must be 2."
  #endif
  Adafruit_USBD_CDC hemyBasePort;            // the second port, for the Polar Base. Used in src/plugins/baseLink

  size_t hemyUsbWrite(uint8_t port, const uint8_t *data, size_t length) {
    if (!tud_ready() || tud_cdc_n_write_available(port) < length) return 0;
    length = tud_cdc_n_write(port, data, length);
    tud_cdc_n_write_flush(port);
    return length;
  }

  // The library restarts the chip at once when a program opens the port at 1200 baud and closes it: with the motors on and the
  // brake open. Here :EUPDATE# does it in the right order. See platformio-erb.ini
  extern "C" void __wrap__Z21TinyUSB_Port_EnterDFUv(void) {}

  // If the program hangs:
  //   after 0.5 s in a fast move   no more steps, both motors hold. If the program comes back, it stops with a fault
  //   after 7 s                    no more steps at all, the brake closes. The motors still hold
  //   after 8 s                    the watchdog restarts the chip: motors off
  // It begins with the main loop: the very first start may write the memory for 40 s
  #include <hardware/watchdog.h>
  #include <pico/time.h>
  #include "lib/tasks/OnTask.h"
  static volatile uint32_t aliveAt = 0;
  static bool watch(repeating_timer_t *) {
    uint32_t silence = time_us_32() - aliveAt;
    if (silence > 500000 && (hemyFast[0] || hemyFast[1])) hemyStepsHeld = true;
    if (silence > 7000000) { hemyStepsHeld = true; gpio_put(HEMY_BRAKE_PIN, false); }
    return true;
  }
  static void hemyWatchdog() {
    static bool running = false;
    static repeating_timer_t timer;
    aliveAt = time_us_32();
    if (running) watchdog_update(); else { watchdog_enable(8000, true); running = add_repeating_timer_ms(50, watch, NULL, &timer); }
  }
#endif

void hemyErbInit() {
  // the brake first: closed
  brake.init();

  #ifdef ARDUINO_ARCH_RP2040
    Serial1.setTX(HEMY_WIFI_TX_PIN);
    Serial1.setRX(HEMY_WIFI_RX_PIN);
    Serial1.setFIFOSize(512);
    HAL_Wire.setSDA(HEMY_SDA_PIN);
    HAL_Wire.setSCL(HEMY_SCL_PIN);
    HAL_Wire.setClock(HAL_WIRE_CLOCK);
    HAL_Wire.setTimeout(15, true);           // ms. This library waits for one second by default: a memory that does not answer would stop the mount

    // The name that the computer shows. The first port is the mount, the second one the Polar Base.
    // The computer may have read the list of the ports already: go away for a moment, and come back with two
    TinyUSBDevice.setManufacturerDescriptor("HEMY");
    TinyUSBDevice.setProductDescriptor("HEMY v2.1");
    hemyBasePort.begin(115200);
    TinyUSBDevice.detach();
    delay(20);
    TinyUSBDevice.attach();

    // the calculation of an alignment on six stars takes 5 s, and lets only the higher priorities run
    tasks.add(50, 0, true, 1, hemyWatchdog, "HemyDog");
  #endif
}

#endif
