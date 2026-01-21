#custom modules:
from auth import login

from module.payment import pay_fee


login("admin")
pay_fee(100)