#pragma once
#include <stdint.h>
#define ESP_IMAGE_HEADER_MAGIC 0xE9
#define CONFIG_IDF_FIRMWARE_CHIP_ID 5
struct __attribute__((packed)) esp_image_header_t { uint8_t magic, segments, spi_mode, spi_speed; uint32_t entry; uint8_t wp_pin, pins[3]; uint16_t chip_id; uint8_t rest[10]; };
