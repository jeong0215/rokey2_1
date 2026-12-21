#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



// Corresponds to my_interfaces__msg__OrderBoard

// This struct is not documented.
#[allow(missing_docs)]

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct OrderBoard {

    // This member is not documented.
    #[allow(missing_docs)]
    pub board: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub wrong_left: i32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub status: std::string::String,

}



impl Default for OrderBoard {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::OrderBoard::default())
  }
}

impl rosidl_runtime_rs::Message for OrderBoard {
  type RmwMsg = super::msg::rmw::OrderBoard;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        board: msg.board.as_str().into(),
        wrong_left: msg.wrong_left,
        status: msg.status.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        board: msg.board.as_str().into(),
      wrong_left: msg.wrong_left,
        status: msg.status.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      board: msg.board.to_string(),
      wrong_left: msg.wrong_left,
      status: msg.status.to_string(),
    }
  }
}


