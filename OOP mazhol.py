from OOP import *

amir = bankAccount(1000, "amirmahdi")
sara = bankAccount(2000, "sara")

sara.deposit(500)
amir.deposit(1000)

amir.withdrow(100)

amir.trancfer(100, sara)

mmd = InterestRewardsAcct(1000, "mmd")

mmd.getbalance()
mmd.deposit(100)
mmd.trancfer(100, amir)

sam = SavingAcct(1000, "sam")

sam.getbalance()

sam.deposit(100)

sam.trancfer(10000, sara)
sam.trancfer(100, sara)
print("hii")
