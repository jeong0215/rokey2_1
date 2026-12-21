// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from my_interfaces:msg/OrderBoard.idl
// generated code does not contain a copyright notice
#include "my_interfaces/msg/detail/order_board__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `board`
// Member `status`
#include "rosidl_runtime_c/string_functions.h"

bool
my_interfaces__msg__OrderBoard__init(my_interfaces__msg__OrderBoard * msg)
{
  if (!msg) {
    return false;
  }
  // board
  if (!rosidl_runtime_c__String__init(&msg->board)) {
    my_interfaces__msg__OrderBoard__fini(msg);
    return false;
  }
  // wrong_left
  // status
  if (!rosidl_runtime_c__String__init(&msg->status)) {
    my_interfaces__msg__OrderBoard__fini(msg);
    return false;
  }
  return true;
}

void
my_interfaces__msg__OrderBoard__fini(my_interfaces__msg__OrderBoard * msg)
{
  if (!msg) {
    return;
  }
  // board
  rosidl_runtime_c__String__fini(&msg->board);
  // wrong_left
  // status
  rosidl_runtime_c__String__fini(&msg->status);
}

bool
my_interfaces__msg__OrderBoard__are_equal(const my_interfaces__msg__OrderBoard * lhs, const my_interfaces__msg__OrderBoard * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // board
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->board), &(rhs->board)))
  {
    return false;
  }
  // wrong_left
  if (lhs->wrong_left != rhs->wrong_left) {
    return false;
  }
  // status
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->status), &(rhs->status)))
  {
    return false;
  }
  return true;
}

bool
my_interfaces__msg__OrderBoard__copy(
  const my_interfaces__msg__OrderBoard * input,
  my_interfaces__msg__OrderBoard * output)
{
  if (!input || !output) {
    return false;
  }
  // board
  if (!rosidl_runtime_c__String__copy(
      &(input->board), &(output->board)))
  {
    return false;
  }
  // wrong_left
  output->wrong_left = input->wrong_left;
  // status
  if (!rosidl_runtime_c__String__copy(
      &(input->status), &(output->status)))
  {
    return false;
  }
  return true;
}

my_interfaces__msg__OrderBoard *
my_interfaces__msg__OrderBoard__create(void)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  my_interfaces__msg__OrderBoard * msg = (my_interfaces__msg__OrderBoard *)allocator.allocate(sizeof(my_interfaces__msg__OrderBoard), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(my_interfaces__msg__OrderBoard));
  bool success = my_interfaces__msg__OrderBoard__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
my_interfaces__msg__OrderBoard__destroy(my_interfaces__msg__OrderBoard * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    my_interfaces__msg__OrderBoard__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
my_interfaces__msg__OrderBoard__Sequence__init(my_interfaces__msg__OrderBoard__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  my_interfaces__msg__OrderBoard * data = NULL;

  if (size) {
    if (size > SIZE_MAX / sizeof(my_interfaces__msg__OrderBoard)) {
      return false;
    }
    data = (my_interfaces__msg__OrderBoard *)allocator.zero_allocate(size, sizeof(my_interfaces__msg__OrderBoard), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = my_interfaces__msg__OrderBoard__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        my_interfaces__msg__OrderBoard__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
my_interfaces__msg__OrderBoard__Sequence__fini(my_interfaces__msg__OrderBoard__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      my_interfaces__msg__OrderBoard__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

my_interfaces__msg__OrderBoard__Sequence *
my_interfaces__msg__OrderBoard__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  my_interfaces__msg__OrderBoard__Sequence * array = (my_interfaces__msg__OrderBoard__Sequence *)allocator.allocate(sizeof(my_interfaces__msg__OrderBoard__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = my_interfaces__msg__OrderBoard__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
my_interfaces__msg__OrderBoard__Sequence__destroy(my_interfaces__msg__OrderBoard__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    my_interfaces__msg__OrderBoard__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
my_interfaces__msg__OrderBoard__Sequence__are_equal(const my_interfaces__msg__OrderBoard__Sequence * lhs, const my_interfaces__msg__OrderBoard__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!my_interfaces__msg__OrderBoard__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
my_interfaces__msg__OrderBoard__Sequence__copy(
  const my_interfaces__msg__OrderBoard__Sequence * input,
  my_interfaces__msg__OrderBoard__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    if (input->size > SIZE_MAX / sizeof(my_interfaces__msg__OrderBoard)) {
      return false;
    }
    const size_t allocation_size =
      input->size * sizeof(my_interfaces__msg__OrderBoard);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    my_interfaces__msg__OrderBoard * data =
      (my_interfaces__msg__OrderBoard *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!my_interfaces__msg__OrderBoard__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          my_interfaces__msg__OrderBoard__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!my_interfaces__msg__OrderBoard__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
