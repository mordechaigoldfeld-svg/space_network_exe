from space_network_lib import SpaceEntity, Packet, SpaceNetwork, DataCorruptedError, TemporalInterferenceError, \
    LinkTerminatedError, OutOfRangeError, CommsError
from space_exe import Satelite,BrokenConnectionError,attempt_transmission,Earth,RelayPacket
import time



sat1=Satelite('sat1',100)
sat2=Satelite('sat2',200)
packet=Packet('im data',sat1,sat2)
sn=SpaceNetwork(4,0.7)
earth=Earth('earth',0)
p_final=Packet('hello from world',sat1,sat2)
p_earth_to_sat1=RelayPacket(p_final,earth,sat1)


try:
    attempt_transmission(sn, packet)
except BrokenConnectionError:
    print('Transmission failed')

