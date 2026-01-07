"""Serve all the packets."""

from router import EndDevice, Packet, Router


class EndDevicePlus(EndDevice):
    """
    End Device Plus class.

    This class extends the EndDevice class from EX12.
    """

    def __init__(self):
        """Initialize End Device Plus."""
        super().__init__()

    def get_message(self, id: int) -> str:
        """
        Get message from packets by ID.

        Message is a string formed by the contents of all received packets with the specified ID.

        Make sure you pay attention to the correct order of the packets using their sequence number.
        If the device has not received any packets with this ID, return an empty string.
        There must be no extra symbols between the contents of two packets.

        If some packets have been lost (such as there being packets 1 and 3, but not packet 2),
        then add an underscore (_) in place of each missing packet.
        """
        packets: list[Packet] = sorted(
            self.get_all_packets_by_id(id), key=lambda x: x.sequence_number
        )

        if not packets:
            return ""

        temp: list[str] = ["_" for _ in range(packets[-1].sequence_number)]
        for i in packets:
            temp[i.sequence_number - 1] = i.content

        return "".join(temp)


class RouterPlus(Router):
    """
    Router Plus class.

    This class extends the Router class from EX12.
    """

    def __init__(self, ip_address: str):
        """Initialize Router Plus."""
        super().__init__(ip_address)

    def receive_packet(self, packet: Packet) -> None:
        """
        Receive a Packet from the Internet with additional fuctionality.

        If packet's destination IP ends with .255 then the packet has to be sent to every known device on the router.
        In any other case packet should be handled like it was was handled in Router. (use super())

        Remember to check that the subnet of the packet matches the subnet of the router before sending it out.
        """
        if packet.destination_ip.endswith(".255"):
            for i in self.hosts.values():
                if i.ip_address.startswith(packet.destination_ip[:-3]):
                    i.add_packet(packet)
        else:
            super().receive_packet(packet)

    def restart_router(self) -> None:
        """
        Restart the router.

        Upon restarting the router all of the devices get new IP addresses.
        None of the devices can have the same IP that they had before the restart.

        Make sure the order of devices does not change when RouterPlus restarts.
        New IP-s for the devices can not go out of the allowed IP range [2-254].
        """
        copied = list(self.hosts.values()).copy()
        self.hosts.clear()

        for i in copied:
            old_ip = i.get_ip_address().split(".")[-1]

            # host_portions = list(map(lambda x: x.split(".")[-1], self.hosts))

            host = int(old_ip) + 1

            if host > 254:
                host = 2

            new_ip = self.subnet + "." + str(host)

            i.set_ip_address(new_ip)

            self.hosts[new_ip] = i


class Server:
    """Server class."""

    def __init__(self):
        """Initialize server."""
        self.ip_address = ""
        self.routers = {}

    @staticmethod
    def __validate_ipv4(ip_address: str):
        try:
            octet_list: list[str] = ip_address.split(".")

            for i in octet_list:
                if i == "":
                    return False

                if i[0] == "0" and i != "0":
                    return False

            if len(octet_list) != 4:
                return False

            octet_list_int: list[int] = list(map(int, octet_list))

            for i in octet_list_int:
                if i > 255 or i < 0:
                    return False

            if octet_list_int[-1] >= 255 or octet_list_int[-1] <= 1:
                return False
        except ValueError:
            return False

        return True

    def split_message(self, message: str) -> list[str]:
        """
        Split message into smaller pieces.

        Because the maximum content length for a packet is 5 symbols,
        then we have to split up bigger messages in order to send them over the network.

        The messages have to be split into maximum length pieces and put into a list in the correct order.
        The list of message pieces has to be returned.

        If the message is exactly 5 symbols or less then just return the message in a list.
        Example:
            "Hello World" -> ["Hello", " Worl", "d"]
        """
        fivers = len(message) / 5

        temp = []
        for _ in range(int(fivers)):
            temp.append(message[:5])
            message = message[5:]

        if message:
            temp.append(message)

        return temp if temp else [""]

    def set_ip_address(self, ip_address: str) -> None:
        """
        Set an IP address for the Server.

        Make sure to validate the IP address here.
        A Server's IP cannot end with 0 (network identifier), 1 (router) or 255 (broadcast).
        If given IP is not a valid IP, do not modify the current IP address.
        """
        if not self.__validate_ipv4(ip_address):
            return

        self.ip_address = ip_address

    def get_ip_address(self) -> str:
        """Return the current IP address of the server."""
        return self.ip_address

    def add_router(self, router: Router) -> bool:
        """
        Add router to the server.

        Same router can not be added to the server multiple times.

        The method should return True if a router was added to the server, else False.
        """
        if router in self.routers.values():
            return False

        self.routers[router.subnet] = router

        return True

    def remove_router(self, router: Router) -> bool:
        """
        Remove a router from the server.

        If a router is removed from the router, then the server can no longer send
        packets to the router.

        The method should return True if a router was removed from the server, else False.
        """
        return False if not self.routers.pop(router.subnet, False) else True

    def get_routers(self) -> list[Router]:
        """Get all routers that are connected to the server in the order they were connected."""
        return list(self.routers.values())

    @staticmethod
    def __validate_broadcast_ip(ip_address: str) -> bool:
        """Validate."""
        try:
            octet_list: list[str] = ip_address.split(".")

            for i in octet_list:
                if i == "":
                    raise ValueError

                if i[0] == "0" and i != "0":
                    raise ValueError

            octet_list_int: list[int] = list(map(int, octet_list))

            if len(octet_list_int) != 4:
                raise ValueError

            for i in octet_list_int:
                if i > 255 or i < 0:
                    raise ValueError

        except ValueError:
            return False

        return True

    def send_packet_to_ip(self, packet: Packet) -> None:
        """
        Send a Packet to a device with the Packet's destination IP address.

        You'll first need to check your connected routers to see if any of them have
        the same subnet as the target IP address.

        If there are no suitable routers or the IP address is invalid, drop the packet (do not send it).
        Also, packet should be dropped if packet's content size is over the limit (5 symbols).

        If you find a router with the same subnet as the target IP, you can use that router's
        receive_packet() method to handle the rest of the delivery.
        """
        if not self.__validate_broadcast_ip(packet.destination_ip):
            return

        if len(packet.content) > 5:
            return

        for i in self.routers.keys():
            subnetty = ".".join(packet.destination_ip.split(".")[:-1])
            if subnetty == i:
                self.routers[i].receive_packet(packet)

    def send_message_to_ip(self, message: str, ip_address: str, id: int) -> None:
        """
        Send message to given IP addess.

        You have to create new Packets to be sent yourself.
        Remember that a Packet's content can not be longer than 5 symbols.

        Given ID is used to differentiate messages.
        This ID has to be used in the packets.

        You should use send_packet_to_ip() method here.
        """
        splitted_message = self.split_message(message)

        packets: list[Packet] = [
            Packet(splitted_message[i], self.ip_address, ip_address, id, i + 1)
            for i in range(len(splitted_message))
        ]

        for i in packets:
            self.send_packet_to_ip(i)

    def send_message_to_all(self, message: str, id: int) -> None:
        """
        Send message to every known router and to every end device on these routers.

        You should use send_message_to_ip() method here.
        Sending to every end device should be handled by the router.
        """
        routers = self.get_routers()

        for i in routers:
            ip = ".".join(i.get_ip_address().split(".")[:-1]) + ".255"

            self.send_message_to_ip(message, ip, id)


if __name__ == "__main__":
    router = RouterPlus("192.168.0.1")
    devices = [EndDevicePlus() for _ in range(253)]
    for device in devices:
        router.add_device(device)
    router.restart_router()
    print(sorted(router.hosts.keys()))
