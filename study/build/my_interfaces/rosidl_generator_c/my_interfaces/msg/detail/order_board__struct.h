// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from my_interfaces:msg/OrderBoard.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "my_interfaces/msg/order_board.h"


#ifndef MY_INTERFACES__MSG__DETAIL__ORDER_BOARD__STRUCT_H_
#define MY_INTERFACES__MSG__DETAIL__ORDER_BOARD__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Constants defined in the message

// Include directives for member types
// Member 'board'
// Member 'status'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/OrderBoard in the package my_interfaces.
typedef struct my_interfaces__msg__OrderBoard
{
  rosidl_runtime_c__String board;
  int32_t wrong_left;
  rosidl_runtime_c__String status;
} my_interfaces__msg__OrderBoard;

// Struct for a sequence of my_interfaces__msg__OrderBoard.
typedef struct my_interfaces__msg__OrderBoard__Sequence
{
  my_interfaces__msg__OrderBoard * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} my_interfaces__msg__OrderBoard__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // MY_INTERFACES__MSG__DETAIL__ORDER_BOARD__STRUCT_H_
