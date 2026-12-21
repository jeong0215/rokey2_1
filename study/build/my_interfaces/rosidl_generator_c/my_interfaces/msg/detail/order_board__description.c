// generated from rosidl_generator_c/resource/idl__description.c.em
// with input from my_interfaces:msg/OrderBoard.idl
// generated code does not contain a copyright notice

#include "my_interfaces/msg/detail/order_board__functions.h"

ROSIDL_GENERATOR_C_PUBLIC_my_interfaces
const rosidl_type_hash_t *
my_interfaces__msg__OrderBoard__get_type_hash(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_type_hash_t hash = {1, {
      0xac, 0x1f, 0x01, 0x74, 0xcd, 0xb9, 0xe2, 0xa4,
      0x13, 0x68, 0x37, 0x4e, 0x13, 0x5a, 0xab, 0x27,
      0x57, 0x9e, 0x2f, 0xb2, 0x47, 0xd5, 0x65, 0x01,
      0xed, 0x21, 0xec, 0xca, 0x3a, 0xc5, 0xd3, 0x17,
    }};
  return &hash;
}

#include <assert.h>
#include <string.h>

// Include directives for referenced types

// Hashes for external referenced types
#ifndef NDEBUG
#endif

static char my_interfaces__msg__OrderBoard__TYPE_NAME[] = "my_interfaces/msg/OrderBoard";

// Define type names, field names, and default values
static char my_interfaces__msg__OrderBoard__FIELD_NAME__board[] = "board";
static char my_interfaces__msg__OrderBoard__FIELD_NAME__wrong_left[] = "wrong_left";
static char my_interfaces__msg__OrderBoard__FIELD_NAME__status[] = "status";

static rosidl_runtime_c__type_description__Field my_interfaces__msg__OrderBoard__FIELDS[] = {
  {
    {my_interfaces__msg__OrderBoard__FIELD_NAME__board, 5, 5},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_STRING,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {my_interfaces__msg__OrderBoard__FIELD_NAME__wrong_left, 10, 10},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_INT32,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {my_interfaces__msg__OrderBoard__FIELD_NAME__status, 6, 6},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_STRING,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
};

const rosidl_runtime_c__type_description__TypeDescription *
my_interfaces__msg__OrderBoard__get_type_description(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static bool constructed = false;
  static const rosidl_runtime_c__type_description__TypeDescription description = {
    {
      {my_interfaces__msg__OrderBoard__TYPE_NAME, 28, 28},
      {my_interfaces__msg__OrderBoard__FIELDS, 3, 3},
    },
    {NULL, 0, 0},
  };
  if (!constructed) {
    constructed = true;
  }
  return &description;
}

static char toplevel_type_raw_source[] =
  "string board\n"
  "int32 wrong_left\n"
  "string status";

static char msg_encoding[] = "msg";

// Define all individual source functions

const rosidl_runtime_c__type_description__TypeSource *
my_interfaces__msg__OrderBoard__get_individual_type_description_source(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static const rosidl_runtime_c__type_description__TypeSource source = {
    {my_interfaces__msg__OrderBoard__TYPE_NAME, 28, 28},
    {msg_encoding, 3, 3},
    {toplevel_type_raw_source, 44, 44},
  };
  return &source;
}

const rosidl_runtime_c__type_description__TypeSource__Sequence *
my_interfaces__msg__OrderBoard__get_type_description_sources(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_runtime_c__type_description__TypeSource sources[1];
  static const rosidl_runtime_c__type_description__TypeSource__Sequence source_sequence = {sources, 1, 1};
  static bool constructed = false;
  if (!constructed) {
    sources[0] = *my_interfaces__msg__OrderBoard__get_individual_type_description_source(NULL),
    constructed = true;
  }
  return &source_sequence;
}
