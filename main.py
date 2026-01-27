from space_network_lib import SpaceEntity, Packet, SpaceNetwork, DataCorruptedError, TemporalInterferenceError, \
    LinkTerminatedError, OutOfRangeError, CommsError
from space_exe import Satelite,BrokenConnectionError,attempt_transmission
import time



sat1=Satelite('sat1',100)
sat2=Satelite('sat2',200)
packet=Packet('im data',sat1,sat2)
sn=SpaceNetwork(3,0.7)


try:
    attempt_transmission(sn, packet)
except BrokenConnectionError:
    print('Transmission failed')

