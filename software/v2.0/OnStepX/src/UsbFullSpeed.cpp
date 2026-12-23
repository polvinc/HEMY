// HEMY: force the Teensy 4.x / MicroMod USB port to 12 Mbit/s (full speed).
// Same register write as the commented line at the end of usb_init() in the
// Teensy core (teensy4/usb.c), but applied from the sketch: the core stays unmodified.
// The bit must be set after usb_init(), which resets the controller, and before the
// computer's first bus reset. startup_middle_hook() runs just before usb_init();
// it borrows the 1 ms SysTick interrupt until the bit is set.
#include "Common.h"

#ifndef HEMY_USB_FULL_SPEED
  #define HEMY_USB_FULL_SPEED OFF
#endif

#if HEMY_USB_FULL_SPEED == ON && defined(__IMXRT1062__) && !defined(USB_DISABLED)

extern "C" void systick_isr(void);
extern "C" void usb_isr(void);
extern "C" void startup_middle_hook(void);

static void systickUsbFullSpeed(void) {
  systick_isr();
  // usb_init() installs usb_isr after its controller reset, then sets the run bit
  if (_VectorsRam[IRQ_USB1 + 16] == usb_isr && (USB1_USBCMD & USB_USBCMD_RS)) {
    USB1_PORTSC1 |= USB_PORTSC1_PFSC;
    _VectorsRam[15] = systick_isr;
  }
}

extern "C" void startup_middle_hook(void) {
  _VectorsRam[15] = systickUsbFullSpeed;
}

#endif
