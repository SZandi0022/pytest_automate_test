import pytest
from user_controller import usercontroller
 @pytest.fixture
    def UserController():
   # """""Create a frwsh instance of UserController"""""
        return user_controller()

def test_add_user(usercontroller):
    assert user_controller.add_user("jack_brown", "jack@gmail.com")
    assert user_controller.get_user("jack_brown") == "jack@gmail.com"

def test_add_duplicate_user(usercontroller):
    user_controller.add_user("jack_brown", "jack@gmail.com")
    with pytest.raises(ValueError):
        user_controller.add_user("jack_brown", "jack@gmail.com")