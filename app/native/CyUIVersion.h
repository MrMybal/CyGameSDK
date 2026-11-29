#pragma once
#include <cyui/CyUI.h>
#include <string_view>
static_assert(CYUI_VERSION_NUM == 10300, "CyGameSDK requires the locked CyUI 1.3.0");
static_assert(std::string_view(CYUI_VERSION) == "1.3.0", "Unexpected CyUI headers");
