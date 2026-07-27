#pragma once

// GCC and Clang provide 128-bit integers as an extension. Naming the extended
// types once behind __extension__ keeps individual solutions clean under
// -pedantic while preserving exact integer arithmetic.
#if defined(__GNUC__) || defined(__clang__)
__extension__ typedef __int128 euler_i128;
__extension__ typedef unsigned __int128 euler_u128;
#else
#error "These Project Euler solutions require compiler support for 128-bit integers."
#endif
