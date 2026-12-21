// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from my_interfaces:msg/OrderBoard.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "my_interfaces/msg/order_board.hpp"


#ifndef MY_INTERFACES__MSG__DETAIL__ORDER_BOARD__BUILDER_HPP_
#define MY_INTERFACES__MSG__DETAIL__ORDER_BOARD__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "my_interfaces/msg/detail/order_board__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace my_interfaces
{

namespace msg
{

namespace builder
{

class Init_OrderBoard_status
{
public:
  explicit Init_OrderBoard_status(::my_interfaces::msg::OrderBoard & msg)
  : msg_(msg)
  {}
  ::my_interfaces::msg::OrderBoard status(::my_interfaces::msg::OrderBoard::_status_type arg)
  {
    msg_.status = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_interfaces::msg::OrderBoard msg_;
};

class Init_OrderBoard_wrong_left
{
public:
  explicit Init_OrderBoard_wrong_left(::my_interfaces::msg::OrderBoard & msg)
  : msg_(msg)
  {}
  Init_OrderBoard_status wrong_left(::my_interfaces::msg::OrderBoard::_wrong_left_type arg)
  {
    msg_.wrong_left = std::move(arg);
    return Init_OrderBoard_status(msg_);
  }

private:
  ::my_interfaces::msg::OrderBoard msg_;
};

class Init_OrderBoard_board
{
public:
  Init_OrderBoard_board()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_OrderBoard_wrong_left board(::my_interfaces::msg::OrderBoard::_board_type arg)
  {
    msg_.board = std::move(arg);
    return Init_OrderBoard_wrong_left(msg_);
  }

private:
  ::my_interfaces::msg::OrderBoard msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_interfaces::msg::OrderBoard>()
{
  return my_interfaces::msg::builder::Init_OrderBoard_board();
}

}  // namespace my_interfaces

#endif  // MY_INTERFACES__MSG__DETAIL__ORDER_BOARD__BUILDER_HPP_
