#include "wire.h"

#include <Arduino.h>
#include <hardware/gpio.h>
#include <hardware/structs/timer.h>

#include <initializer_list>

#include "hemy/erb_board.h"
#include "wire_rules.h"

namespace wire {
namespace {

constexpr uint8_t kRegCounter = 0x02, kRegReplyDelay = 0x03;
uint8_t picture[kSamples];
uint32_t hold[2] = {16, 16};  // bits during which we keep the wire high after a question. 16 or 0: the one that works is kept

void __not_in_flash_func(sendBytes)(uint8_t pin, const uint8_t *data, size_t n) {
  uint32_t t = timer_hw->timerawl + 2;
  auto put = [&](bool level) {
    while (static_cast<int32_t>(timer_hw->timerawl - t) < 0) {}
    gpio_put(pin, level);
    t += kBitUs;
  };
  for (size_t i = 0; i < n; ++i) {
    put(false);
    for (int b = 0; b < 8; ++b) put(data[i] >> b & 1);
    put(true);
  }
  while (static_cast<int32_t>(timer_hw->timerawl - t) < 0) {}
}

void __not_in_flash_func(exchange)(uint8_t pin, const uint8_t *question, uint32_t bits) {
  noInterrupts();  // on this core only: the steps are made by the other one
  sendBytes(pin, question, 4);
  busy_wait_us_32(bits * kBitUs);
  gpio_set_dir(pin, GPIO_IN);
  uint32_t t = timer_hw->timerawl + 1;
  for (size_t i = 0; i < kSamples; ++i, ++t) {
    while (static_cast<int32_t>(timer_hw->timerawl - t) < 0) {}
    picture[i] = gpio_get(pin);
  }
  gpio_put(pin, true);
  gpio_set_dir(pin, GPIO_OUT);
  interrupts();
}

bool ask(int driver, uint8_t reg, uint32_t &value, uint32_t bits) {
  uint8_t question[4];
  hemy::tmcReadRequest(0, reg, question);
  exchange(board::kPins[driver].wire, question, bits);
  delayMicroseconds(100);
  return findAnswer(picture, kSamples, reg, value);
}

}  // namespace

void begin() {
  for (const board::AxisPins &p : board::kPins) {
    gpio_init(p.wire);
    gpio_disable_pulls(p.wire);
    gpio_put(p.wire, true);
    gpio_set_dir(p.wire, GPIO_OUT);
  }
}

void write(int driver, uint8_t reg, uint32_t value) {
  uint8_t frame[8];
  hemy::tmcWriteRequest(0, reg, value, frame);
  noInterrupts();
  sendBytes(board::kPins[driver].wire, frame, 8);
  interrupts();
  delayMicroseconds(100);
}

bool read(int driver, uint8_t reg, uint32_t &value) {
  const uint32_t usual = hold[driver];
  for (uint32_t bits : {usual, usual, usual, 16u - usual, 16u - usual}) {
    if (ask(driver, reg, value, bits)) { hold[driver] = bits; return true; }
    write(driver, kRegReplyDelay, 2 << 8);  // 24 bits before an answer: a driver that has lost its 12 V has forgotten it
  }
  return false;
}

bool configure(int driver, int mA) {
  const uint32_t cs = static_cast<uint32_t>(currentScale(mA));
  const struct { uint8_t reg; uint32_t value; } all[] = {
      {0x00, kGeneral},
      {0x10, 5u << 16 | cs << 8 | cs / 2},  // half of the current at rest: for 5 s only, then none
      {0x11, 20},
      {0x13, 0},                            // quiet mode at every speed
      {0x14, 0},                            // StallGuard output off
      {0x40, 0},
      {0x42, 0},                            // no CoolStep
      {0x6C, kChopper}};
  for (int attempt = 0; attempt < 3; ++attempt) {
    uint32_t before = 0, after = 0;
    write(driver, kRegReplyDelay, 2 << 8);
    const bool heard = read(driver, kRegCounter, before);
    for (const auto &r : all) write(driver, r.reg, r.value);
    if (heard && read(driver, kRegCounter, after) && static_cast<uint8_t>(after - before) == sizeof all / sizeof *all) return true;
  }
  return false;
}

}  // namespace wire
