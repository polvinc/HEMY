#pragma once
#include <Arduino.h>
void gpio_init(uint pin);
void gpio_put(uint pin, bool level);
bool gpio_get(uint pin);
void gpio_set_dir(uint pin, bool out);
void gpio_set_mask(uint32_t mask);
void gpio_clr_mask(uint32_t mask);
inline void gpio_disable_pulls(uint) {}
inline void gpio_pull_up(uint) {}
