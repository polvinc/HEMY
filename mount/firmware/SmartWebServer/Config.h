/* ---------------------------------------------------------------------------------------------------------------------------------
 *                                       Configuration for the OnStep SmartWebServer
 *
 *           For more information on setting up the Smart Web Server see https://onstep.groups.io/g/main/wiki/7119
 *                               and join the OnStep Groups.io at https://groups.io/g/onstep
 * 
 *         *** Read the compiler warnings and errors, they are there to help guard against invalid configurations ***
 *
 *      HEMY: the module makes its own Wi-Fi network, "HEMY-SWS", with the password "password". The web page is at
 *      "192.168.0.1" and the cmd channels are at "192.168.0.1:9996 to 9999". Change the name and the passwords in the page.
 *      If you are locked out, select "Erase All Flash Before Sketch Upload: Enabled" in the Tools menu of the Arduino IDE
 *      and flash again.
 *
 * ---------------------------------------------------------------------------------------------------------------------------------
 * ADJUST THE FOLLOWING TO CONFIGURE YOUR CONTROLLER FEATURES ----------------------------------------------------------------------
 *
 * <-Req'd = always must set, <-Often = usually must set, Option = optional, Adjust = adjust as req'd, Infreq = infrequently changed
 */
//      Parameter Name              Value   Default  Notes                                                                      Hint

// =================================================================================================================================
// CONTROLLER ======================================================================================================================

#define HOST_NAME            "HEMY-SWS" // p-SWS", This devices name up to 16 chars (the mDNS name is "hemysws.local".)     Adjust

// OPERATIONAL MODE ----------------------------------------------------------------------------------------------------------------
#define OPERATIONAL_MODE             WIFI //   WIFI, The HEMY web page works only with this one.                             <-Req'd

// SERIAL PORTS --------------------------------------------------------------------------------------------------------------------
#define SERIAL_BAUD_DEFAULT          9600 //   9600, Common baud rates for this parameter are 9600,19200,57600,115200,etc.    Infreq
                                          //         The OnStep serial port this is wired to must use the same rate above.
#define SERIAL_BAUD                115200 // 115200, Or use 19200,57600,115200,230400,460800 (not all devices support > 115200)
                                          //         (OnStep and here.)

// STATUS LED ----------------------------------------------------------------------------------------------------------------------
#define LED_STATUS                     ON //     ON, Enable LED, steady once the mount answers.                               Infreq

// THAT'S IT FOR USER CONFIGURATION!
// -------------------------------------------------------------------------------
#include "Extended.config.h"
