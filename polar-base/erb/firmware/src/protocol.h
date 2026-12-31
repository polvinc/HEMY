// One line of a PC in, one answer out. The OAPA protocol, see polar-base/firmware/PROTOCOL-OAPA.md. The answers are those
// of the firmware for the E4 board, byte for byte: tests/ compares them.
#pragma once
#include <string>

#define FW_VERSION "3.0.0"  // in the status frame: numbers only, the plugin of N.I.N.A. refuses anything else

namespace protocol {

// port: 0 = USB, 1 = the line of the mount. The answer has no end of line; "?" gives two lines.
std::string answer(const std::string &line, int port);
// An order of the board itself: "$J=..." or "!". Gives the reason when it is refused, else nullptr.
const char *carryOut(const char *order);

}  // namespace protocol
