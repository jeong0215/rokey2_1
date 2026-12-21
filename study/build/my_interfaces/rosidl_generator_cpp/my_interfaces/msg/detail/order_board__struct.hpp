// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from my_interfaces:msg/OrderBoard.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "my_interfaces/msg/order_board.hpp"


#ifndef MY_INTERFACES__MSG__DETAIL__ORDER_BOARD__STRUCT_HPP_
#define MY_INTERFACES__MSG__DETAIL__ORDER_BOARD__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__my_interfaces__msg__OrderBoard __attribute__((deprecated))
#else
# define DEPRECATED__my_interfaces__msg__OrderBoard __declspec(deprecated)
#endif

namespace my_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct OrderBoard_
{
  using Type = OrderBoard_<ContainerAllocator>;

  explicit OrderBoard_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->board = "";
      this->wrong_left = 0l;
      this->status = "";
    }
  }

  explicit OrderBoard_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : board(_alloc),
    status(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->board = "";
      this->wrong_left = 0l;
      this->status = "";
    }
  }

  // field types and members
  using _board_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _board_type board;
  using _wrong_left_type =
    int32_t;
  _wrong_left_type wrong_left;
  using _status_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _status_type status;

  // setters for named parameter idiom
  Type & set__board(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->board = _arg;
    return *this;
  }
  Type & set__wrong_left(
    const int32_t & _arg)
  {
    this->wrong_left = _arg;
    return *this;
  }
  Type & set__status(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->status = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    my_interfaces::msg::OrderBoard_<ContainerAllocator> *;
  using ConstRawPtr =
    const my_interfaces::msg::OrderBoard_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<my_interfaces::msg::OrderBoard_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<my_interfaces::msg::OrderBoard_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      my_interfaces::msg::OrderBoard_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<my_interfaces::msg::OrderBoard_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      my_interfaces::msg::OrderBoard_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<my_interfaces::msg::OrderBoard_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<my_interfaces::msg::OrderBoard_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<my_interfaces::msg::OrderBoard_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__my_interfaces__msg__OrderBoard
    std::shared_ptr<my_interfaces::msg::OrderBoard_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__my_interfaces__msg__OrderBoard
    std::shared_ptr<my_interfaces::msg::OrderBoard_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const OrderBoard_ & other) const
  {
    if (this->board != other.board) {
      return false;
    }
    if (this->wrong_left != other.wrong_left) {
      return false;
    }
    if (this->status != other.status) {
      return false;
    }
    return true;
  }
  bool operator!=(const OrderBoard_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct OrderBoard_

// alias to use template instance with default allocator
using OrderBoard =
  my_interfaces::msg::OrderBoard_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace my_interfaces

#endif  // MY_INTERFACES__MSG__DETAIL__ORDER_BOARD__STRUCT_HPP_
