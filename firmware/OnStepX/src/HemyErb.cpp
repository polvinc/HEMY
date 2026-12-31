// HEMY v2.1 with the board FYSETC ERB V2.0, see HemyErb.h
#include "Common.h"

#if HEMY_ERB == ON

#include "lib/brake/Brake.h"

#ifdef ARDUINO_ARCH_RP2040
  #ifndef USE_TINYUSB
    #error "HEMY on the ERB needs two USB ports. In the Arduino IDE choose Tools > USB Stack > Adafruit TinyUSB."
  #endif
  #include <Adafruit_TinyUSB.h>
  #if CFG_TUD_CDC < 2
    #error "HEMY on the ERB needs two USB ports: CFG_TUD_CDC must be 2."
  #endif
  Adafruit_USBD_CDC hemyBasePort;            // the second port, for the Polar Base. Used in src/plugins/baseLink

  // Watchdog: if the program hangs, for example in a slew, the chip restarts by itself after 8 s. A restart switches both motors
  // off and closes the brake. It begins with the main loop: the very first start may write the memory for 40 s
  #include <hardware/watchdog.h>
  #include "lib/tasks/OnTask.h"
  static void hemyWatchdog() {
    static bool running = false;
    if (running) watchdog_update(); else { watchdog_enable(8000, true); running = true; }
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
    HAL_Wire.setTimeout(15, true);           // ms. This library waits for one second by default: a memory that does not answer would stop the mount

    // The name that the computer shows. The first port is the mount, the second one the Polar Base.
    // The computer may have read the list of the ports already: go away for a moment, and come back with two
    TinyUSBDevice.setManufacturerDescriptor("HEMY");
    TinyUSBDevice.setProductDescriptor("HEMY v2.1");
    hemyBasePort.begin(115200);
    TinyUSBDevice.detach();
    delay(20);
    TinyUSBDevice.attach();

    tasks.add(500, 0, true, 7, hemyWatchdog, "HemyDog");
  #endif
}

#endif
