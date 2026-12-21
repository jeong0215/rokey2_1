// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from my_interfaces:msg/OrderBoard.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "my_interfaces/msg/order_board.hpp"


#ifndef MY_INTERFACES__MSG__DETAIL__ORDER_BOARD__TRAITS_HPP_
#define MY_INTERFACES__MSG__DETAIL__ORDER_BOARD__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "my_interfaces/msg/detail/order_board__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace my_interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const OrderBoard & msg,
  std::ostream & out)
{
  out << "{";
  // member: board
  {
    out << "board: ";
    rosidl_generator_traits::value_to_yaml(msg.board, out);
    out << ", ";
  }

  // member: wrong_left
  {
    out << "wrong_left: ";
    rosidl_generator_traits::value_to_yaml(msg.wrong_left, out);
    out << ", ";
  }

  // member: status
  {
    out << "status: ";
    rosidl_generator_traits::value_to_yaml(msg.status, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const OrderBoard & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: board
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "board: ";
    rosidl_generator_traits::value_to_yaml(msg.board, out);
    out << "\n";
  }

  // member: wrong_left
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "wrong_left: ";
    rosidl_generator_traits::value_to_yaml(msg.wrong_left, out);
    out << "\n";
  }

  // member: status
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "status: ";
    rosidl_generator_traits::value_to_yaml(msg.status, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const OrderBoard & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace my_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use my_interfaces::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const my_interfaces::msg::OrderBoard & msg,
  std::ostream & out, size_t indentation = 0)
{
  my_interfaces::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use my_interfaces::msg::to_yaml() instead")]]
inline std::string to_yaml(const my_interfaces::msg::OrderBoard & msg)
{
  return my_interfaces::msg::to_yaml(msg);
}

template<>
inline const char * data_type<my_interfaces::msg::OrderBoard>()
{
  return "my_interfaces::msg::OrderBoard";
}

template<>
inline const char * name<my_interfaces::msg::OrderBoard>()
{
  return "my_interfaces/msg/OrderBoard";
}

template<>
struct has_fixed_size<my_interfaces::msg::OrderBoard>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<my_interfaces::msg::OrderBoard>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<my_interfaces::msg::OrderBoard>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // MY_INTERFACES__MSG__DETAIL__ORDER_BOARD__TRAITS_HPP_
