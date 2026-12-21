
#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};


#[link(name = "my_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_Goal() -> *const std::ffi::c_void;
}

#[link(name = "my_interfaces__rosidl_generator_c")]
extern "C" {
    fn my_interfaces__action__CheckOrder_Goal__init(msg: *mut CheckOrder_Goal) -> bool;
    fn my_interfaces__action__CheckOrder_Goal__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_Goal>, size: usize) -> bool;
    fn my_interfaces__action__CheckOrder_Goal__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_Goal>);
    fn my_interfaces__action__CheckOrder_Goal__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<CheckOrder_Goal>, out_seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_Goal>) -> bool;
}

// Corresponds to my_interfaces__action__CheckOrder_Goal
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct CheckOrder_Goal {

    // This member is not documented.
    #[allow(missing_docs)]
    pub order: rosidl_runtime_rs::String,

}



impl Default for CheckOrder_Goal {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !my_interfaces__action__CheckOrder_Goal__init(&mut msg as *mut _) {
        panic!("Call to my_interfaces__action__CheckOrder_Goal__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for CheckOrder_Goal {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_Goal__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_Goal__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_Goal__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for CheckOrder_Goal {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for CheckOrder_Goal where Self: Sized {
  const TYPE_NAME: &'static str = "my_interfaces/action/CheckOrder_Goal";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_Goal() }
  }
}


#[link(name = "my_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_Result() -> *const std::ffi::c_void;
}

#[link(name = "my_interfaces__rosidl_generator_c")]
extern "C" {
    fn my_interfaces__action__CheckOrder_Result__init(msg: *mut CheckOrder_Result) -> bool;
    fn my_interfaces__action__CheckOrder_Result__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_Result>, size: usize) -> bool;
    fn my_interfaces__action__CheckOrder_Result__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_Result>);
    fn my_interfaces__action__CheckOrder_Result__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<CheckOrder_Result>, out_seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_Result>) -> bool;
}

// Corresponds to my_interfaces__action__CheckOrder_Result
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct CheckOrder_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub complete: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub wrong: i32,

}



impl Default for CheckOrder_Result {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !my_interfaces__action__CheckOrder_Result__init(&mut msg as *mut _) {
        panic!("Call to my_interfaces__action__CheckOrder_Result__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for CheckOrder_Result {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_Result__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_Result__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_Result__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for CheckOrder_Result {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for CheckOrder_Result where Self: Sized {
  const TYPE_NAME: &'static str = "my_interfaces/action/CheckOrder_Result";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_Result() }
  }
}


#[link(name = "my_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_Feedback() -> *const std::ffi::c_void;
}

#[link(name = "my_interfaces__rosidl_generator_c")]
extern "C" {
    fn my_interfaces__action__CheckOrder_Feedback__init(msg: *mut CheckOrder_Feedback) -> bool;
    fn my_interfaces__action__CheckOrder_Feedback__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_Feedback>, size: usize) -> bool;
    fn my_interfaces__action__CheckOrder_Feedback__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_Feedback>);
    fn my_interfaces__action__CheckOrder_Feedback__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<CheckOrder_Feedback>, out_seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_Feedback>) -> bool;
}

// Corresponds to my_interfaces__action__CheckOrder_Feedback
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct CheckOrder_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub filled: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub total: i32,

}



impl Default for CheckOrder_Feedback {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !my_interfaces__action__CheckOrder_Feedback__init(&mut msg as *mut _) {
        panic!("Call to my_interfaces__action__CheckOrder_Feedback__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for CheckOrder_Feedback {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_Feedback__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_Feedback__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_Feedback__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for CheckOrder_Feedback {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for CheckOrder_Feedback where Self: Sized {
  const TYPE_NAME: &'static str = "my_interfaces/action/CheckOrder_Feedback";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_Feedback() }
  }
}


#[link(name = "my_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_FeedbackMessage() -> *const std::ffi::c_void;
}

#[link(name = "my_interfaces__rosidl_generator_c")]
extern "C" {
    fn my_interfaces__action__CheckOrder_FeedbackMessage__init(msg: *mut CheckOrder_FeedbackMessage) -> bool;
    fn my_interfaces__action__CheckOrder_FeedbackMessage__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_FeedbackMessage>, size: usize) -> bool;
    fn my_interfaces__action__CheckOrder_FeedbackMessage__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_FeedbackMessage>);
    fn my_interfaces__action__CheckOrder_FeedbackMessage__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<CheckOrder_FeedbackMessage>, out_seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_FeedbackMessage>) -> bool;
}

// Corresponds to my_interfaces__action__CheckOrder_FeedbackMessage
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct CheckOrder_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::super::action::rmw::CheckOrder_Feedback,

}



impl Default for CheckOrder_FeedbackMessage {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !my_interfaces__action__CheckOrder_FeedbackMessage__init(&mut msg as *mut _) {
        panic!("Call to my_interfaces__action__CheckOrder_FeedbackMessage__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for CheckOrder_FeedbackMessage {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_FeedbackMessage__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_FeedbackMessage__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_FeedbackMessage__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for CheckOrder_FeedbackMessage {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for CheckOrder_FeedbackMessage where Self: Sized {
  const TYPE_NAME: &'static str = "my_interfaces/action/CheckOrder_FeedbackMessage";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_FeedbackMessage() }
  }
}




#[link(name = "my_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_SendGoal_Request() -> *const std::ffi::c_void;
}

#[link(name = "my_interfaces__rosidl_generator_c")]
extern "C" {
    fn my_interfaces__action__CheckOrder_SendGoal_Request__init(msg: *mut CheckOrder_SendGoal_Request) -> bool;
    fn my_interfaces__action__CheckOrder_SendGoal_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_SendGoal_Request>, size: usize) -> bool;
    fn my_interfaces__action__CheckOrder_SendGoal_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_SendGoal_Request>);
    fn my_interfaces__action__CheckOrder_SendGoal_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<CheckOrder_SendGoal_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_SendGoal_Request>) -> bool;
}

// Corresponds to my_interfaces__action__CheckOrder_SendGoal_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct CheckOrder_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::super::action::rmw::CheckOrder_Goal,

}



impl Default for CheckOrder_SendGoal_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !my_interfaces__action__CheckOrder_SendGoal_Request__init(&mut msg as *mut _) {
        panic!("Call to my_interfaces__action__CheckOrder_SendGoal_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for CheckOrder_SendGoal_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_SendGoal_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_SendGoal_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_SendGoal_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for CheckOrder_SendGoal_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for CheckOrder_SendGoal_Request where Self: Sized {
  const TYPE_NAME: &'static str = "my_interfaces/action/CheckOrder_SendGoal_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_SendGoal_Request() }
  }
}


#[link(name = "my_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_SendGoal_Response() -> *const std::ffi::c_void;
}

#[link(name = "my_interfaces__rosidl_generator_c")]
extern "C" {
    fn my_interfaces__action__CheckOrder_SendGoal_Response__init(msg: *mut CheckOrder_SendGoal_Response) -> bool;
    fn my_interfaces__action__CheckOrder_SendGoal_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_SendGoal_Response>, size: usize) -> bool;
    fn my_interfaces__action__CheckOrder_SendGoal_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_SendGoal_Response>);
    fn my_interfaces__action__CheckOrder_SendGoal_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<CheckOrder_SendGoal_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_SendGoal_Response>) -> bool;
}

// Corresponds to my_interfaces__action__CheckOrder_SendGoal_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct CheckOrder_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::rmw::Time,

}



impl Default for CheckOrder_SendGoal_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !my_interfaces__action__CheckOrder_SendGoal_Response__init(&mut msg as *mut _) {
        panic!("Call to my_interfaces__action__CheckOrder_SendGoal_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for CheckOrder_SendGoal_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_SendGoal_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_SendGoal_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_SendGoal_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for CheckOrder_SendGoal_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for CheckOrder_SendGoal_Response where Self: Sized {
  const TYPE_NAME: &'static str = "my_interfaces/action/CheckOrder_SendGoal_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_SendGoal_Response() }
  }
}


#[link(name = "my_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_GetResult_Request() -> *const std::ffi::c_void;
}

#[link(name = "my_interfaces__rosidl_generator_c")]
extern "C" {
    fn my_interfaces__action__CheckOrder_GetResult_Request__init(msg: *mut CheckOrder_GetResult_Request) -> bool;
    fn my_interfaces__action__CheckOrder_GetResult_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_GetResult_Request>, size: usize) -> bool;
    fn my_interfaces__action__CheckOrder_GetResult_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_GetResult_Request>);
    fn my_interfaces__action__CheckOrder_GetResult_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<CheckOrder_GetResult_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_GetResult_Request>) -> bool;
}

// Corresponds to my_interfaces__action__CheckOrder_GetResult_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct CheckOrder_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,

}



impl Default for CheckOrder_GetResult_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !my_interfaces__action__CheckOrder_GetResult_Request__init(&mut msg as *mut _) {
        panic!("Call to my_interfaces__action__CheckOrder_GetResult_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for CheckOrder_GetResult_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_GetResult_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_GetResult_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_GetResult_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for CheckOrder_GetResult_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for CheckOrder_GetResult_Request where Self: Sized {
  const TYPE_NAME: &'static str = "my_interfaces/action/CheckOrder_GetResult_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_GetResult_Request() }
  }
}


#[link(name = "my_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_GetResult_Response() -> *const std::ffi::c_void;
}

#[link(name = "my_interfaces__rosidl_generator_c")]
extern "C" {
    fn my_interfaces__action__CheckOrder_GetResult_Response__init(msg: *mut CheckOrder_GetResult_Response) -> bool;
    fn my_interfaces__action__CheckOrder_GetResult_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_GetResult_Response>, size: usize) -> bool;
    fn my_interfaces__action__CheckOrder_GetResult_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_GetResult_Response>);
    fn my_interfaces__action__CheckOrder_GetResult_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<CheckOrder_GetResult_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<CheckOrder_GetResult_Response>) -> bool;
}

// Corresponds to my_interfaces__action__CheckOrder_GetResult_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct CheckOrder_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::super::action::rmw::CheckOrder_Result,

}



impl Default for CheckOrder_GetResult_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !my_interfaces__action__CheckOrder_GetResult_Response__init(&mut msg as *mut _) {
        panic!("Call to my_interfaces__action__CheckOrder_GetResult_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for CheckOrder_GetResult_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_GetResult_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_GetResult_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { my_interfaces__action__CheckOrder_GetResult_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for CheckOrder_GetResult_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for CheckOrder_GetResult_Response where Self: Sized {
  const TYPE_NAME: &'static str = "my_interfaces/action/CheckOrder_GetResult_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__my_interfaces__action__CheckOrder_GetResult_Response() }
  }
}






#[link(name = "my_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__my_interfaces__action__CheckOrder_SendGoal() -> *const std::ffi::c_void;
}

// Corresponds to my_interfaces__action__CheckOrder_SendGoal
#[allow(missing_docs, non_camel_case_types)]
pub struct CheckOrder_SendGoal;

impl rosidl_runtime_rs::Service for CheckOrder_SendGoal {
    type Request = CheckOrder_SendGoal_Request;
    type Response = CheckOrder_SendGoal_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__my_interfaces__action__CheckOrder_SendGoal() }
    }
}




#[link(name = "my_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__my_interfaces__action__CheckOrder_GetResult() -> *const std::ffi::c_void;
}

// Corresponds to my_interfaces__action__CheckOrder_GetResult
#[allow(missing_docs, non_camel_case_types)]
pub struct CheckOrder_GetResult;

impl rosidl_runtime_rs::Service for CheckOrder_GetResult {
    type Request = CheckOrder_GetResult_Request;
    type Response = CheckOrder_GetResult_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__my_interfaces__action__CheckOrder_GetResult() }
    }
}


