// HEMY v2.1 with the board FYSETC ERB V2.0 (RP2040, two TMC2209), in place of the HEMY main board, the Teensy, the two TMC5160,
// the brake driver and the link board. Without GPS: the date, the time and the place come from the computer or from the web page.
//
// Config.h includes this file when the processor is an RP2040: nothing to choose. It replaces the pins and what depends on them.
//
//   GEAR MOTOR     = RA:   enable 8, dir 9, step 10, wire 11, DIAG 13
//   SELECTOR MOTOR = DEC:  enable 14, dir 15, step 16, wire 17, DIAG 19
//   header:        2 SDA and 3 SCL = memory, 4 TX and 5 RX = Polar Base, 28 TX and 29 RX = Wi-Fi module
//   ENDSTOP 24 = home sensor of RA, SENSOR 25 = home sensor of DEC (3.3 V, each with 10 kOhm to 3.3 V)
//   SERVO 23 = brake (5 V signal), 20 = green light of the board (on when the pin is low)
// 26 and 27 have a capacitor of 4.7 uF on the board: they carry no fast signal.
#pragma once

// USB, two ports on one cable: the mount, then the Polar Base (src/plugins/baseLink)
#undef  SERIAL_A
#define SERIAL_A                Serial

// Wi-Fi module
#undef  SERIAL_B
#define SERIAL_B                Serial1
#define HEMY_WIFI_TX_PIN        28
#define HEMY_WIFI_RX_PIN        29

// no remote, no GPS
#undef  SERIAL_C
#undef  SERIAL_C_BAUD_DEFAULT
#define SERIAL_C_BAUD_DEFAULT   OFF
#undef  SERIAL_GPS
#undef  SERIAL_GPS_BAUD
#undef  TIME_LOCATION_SOURCE
#define TIME_LOCATION_SOURCE    OFF
#undef  TIME_LOCATION_PPS_SENSE
#define TIME_LOCATION_PPS_SENSE OFF
#undef  PPS_SENSE_PIN
#undef  ADDON_GPIO0_PIN
#undef  ADDON_RESET_PIN

// memory: a small module MB85RC256V, or any FRAM of 8 KB or more at address 0x50. The first 8 KB are used, as on v2.0
#define HAL_Wire                Wire1
#define HAL_WIRE_CLOCK          400000
#define HEMY_SDA_PIN            2
#define HEMY_SCL_PIN            3

// status light
#undef  AUX0_PIN
#define AUX0_PIN                20
#undef  STATUS_LED_ON_STATE
#define STATUS_LED_ON_STATE     LOW
#define MOUNT_LED_ON_STATE      LOW

// brake of the RA axis
#define HEMY_BRAKE_PIN          23

// drivers
#define HEMY_TMC_WIRE
#define SERIAL_TMC              HemyTmcWire
#define SERIAL_TMC_BAUD         125000

#undef  AXIS1_DRIVER_MODEL
#define AXIS1_DRIVER_MODEL      TMC2209
#undef  AXIS1_DRIVER_STATUS
#define AXIS1_DRIVER_STATUS     HIGH             // DIAG is high when the driver has cut its motor
#undef  AXIS1_ENABLE_PIN
#define AXIS1_ENABLE_PIN        8
#undef  AXIS1_DIR_PIN
#define AXIS1_DIR_PIN           9
#undef  AXIS1_STEP_PIN
#define AXIS1_STEP_PIN          10
#undef  AXIS1_M0_PIN
#define AXIS1_M0_PIN            OFF
#undef  AXIS1_M1_PIN
#define AXIS1_M1_PIN            OFF
#undef  AXIS1_M2_PIN
#define AXIS1_M2_PIN            11
#undef  AXIS1_M3_PIN
#define AXIS1_M3_PIN            OFF
#undef  AXIS1_FAULT_PIN
#define AXIS1_FAULT_PIN         13

#undef  AXIS2_DRIVER_MODEL
#define AXIS2_DRIVER_MODEL      TMC2209
#undef  AXIS2_DRIVER_STATUS
#define AXIS2_DRIVER_STATUS     HIGH
#undef  AXIS2_ENABLE_PIN
#define AXIS2_ENABLE_PIN        14
#undef  AXIS2_DIR_PIN
#define AXIS2_DIR_PIN           15
#undef  AXIS2_STEP_PIN
#define AXIS2_STEP_PIN          16
#undef  AXIS2_M0_PIN
#define AXIS2_M0_PIN            OFF
#undef  AXIS2_M1_PIN
#define AXIS2_M1_PIN            OFF
#undef  AXIS2_M2_PIN
#define AXIS2_M2_PIN            17
#undef  AXIS2_M3_PIN
#define AXIS2_M3_PIN            OFF
#undef  AXIS2_FAULT_PIN
#define AXIS2_FAULT_PIN         19

// home sensors: the board already has a resistor to 3.3 V on both inputs
#undef  AXIS1_SENSE_HOME_PIN
#define AXIS1_SENSE_HOME_PIN    24
#undef  AXIS2_SENSE_HOME_PIN
#define AXIS2_SENSE_HOME_PIN    25
#undef  AXIS1_SENSE_HOME_INIT
#define AXIS1_SENSE_HOME_INIT   INPUT
#undef  AXIS2_SENSE_HOME_INIT
#define AXIS2_SENSE_HOME_INIT   INPUT

// called first of all in setup()
void hemyErbInit();
#define PIN_INIT()              hemyErbInit()
