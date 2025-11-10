"""PR12 - Packet."""


class SimplePacket:
    """Simplified Packet class. Analogy - Postcard."""

    def __init__(self, content: str, source_ip: str, destination_ip: str):
        """Initialize packet class."""
        # Write your code here
        self.content = content
        self.source_ip = source_ip
        self.destination_ip = destination_ip

    def __repr__(self) -> str:
        """
        Provide a user-friendly string representation of the packet.

        Format the string of the packet as:
        '[content] from [source_ip] to [destination_ip]'
        """
        # Write your code here
        return f"{self.content} from {self.source_ip} to {self.destination_ip}."


class Device:
    """End device class. Analogy - a house with mailbox."""

    def __init__(self, ip_address: str):
        """
        Initialize the device.

        A device needs an IP address (which may be invalid) and starts with an empty list
        to store received packets (analogy - mailbox).
        This list should be an instance attribute, for example, self.packet_history = [].
        The device should also have a set of blocked IP addresses which it ignores packets from.
        """
        # Write your code here
        self.ip_address = ip_address
        self.packets_history: list[SimplePacket] = []
        self.blocked_ips: list[str] = []

    def get_packet_history(self) -> list[SimplePacket]:
        """Return the packet history (mailbox) of the device."""
        # Write your code here
        return self.packets_history

    def get_ip_address(self) -> str:
        """Return the current IP address of the device."""
        # Write your code here
        return self.ip_address

    def block_ip_address(self, ip_address: str) -> None:
        """
        Block a given IP address.

        The device will ignore all packets from this IP address.
        """
        # Write your code here
        self.blocked_ips.append(ip_address)

    def unblock_ip_address(self, ip_address: str) -> None:
        """
        Unblock a given IP address.

        The device will no longer ignore packets from this IP address.
        """
        # Write your code here
        for i in range(len(self.blocked_ips)):
            if self.blocked_ips[i] == ip_address:
                self.blocked_ips.pop(i)

    def set_new_ip_address(self, ip_address: str) -> None:
        """
        Set a new IP address for the device.

        You don't need to validate the IP address here.
        """
        # Write your code here
        self.ip_address = ip_address

    def receive_packet(self, packet: SimplePacket) -> None:
        """
        Add a given packet to the device's packet history (mailbox).

        We are adding a packet to the history only if the
        device is the destination of the packet.
        If the device is not the destination, do nothing.
        """
        # Write your code here
        if (
            packet.destination_ip == self.ip_address
            and packet.source_ip not in self.blocked_ips
        ):
            self.packets_history.append(packet)

    def send_packet(self, content: str, destination_ip: str) -> SimplePacket:
        """
        Create and return a new SimplePacket.

        The new packet will have this device's IP as the source.
        Analogy - writing and sending a postcard.
        """
        # Write your code here
        the_packet = SimplePacket(content, self.ip_address, destination_ip)

        return the_packet


def validate_ip_simplified(ip_addr: str) -> bool:
    """
    Validate a simplified IP address.

    Validity rules:
    - The address consists of 4 parts (octets) separated by dots.
    - Each part is a number.
    - Each part is between 0 and 255.
    For the sake of this task, numbers starting with 0 are allowed
    (e.g., 034 and 34 are both considered valid octets.)
    """
    # Write your code here
    try:
        octet_list: list[int] = list(map(int, ip_addr.split(".")))

        if len(octet_list) != 4:
            raise ValueError

        for i in octet_list:
            if i > 255 or i < 0:
                raise ValueError

    except ValueError:
        return False

    return True


if __name__ == "__main__":
    """Testing purposes"""
    # Create devices
    device_first = Device("192.168.0.1")
    device_second = Device("192.168.0.2")
    device_third = Device("192.168.0.3")

    # Create packets
    packet_one = SimplePacket(
        "Hello, Device 2!",
        device_first.get_ip_address(),
        device_second.get_ip_address(),
    )
    packet_two = SimplePacket(
        "Hello, Device 3!", device_first.get_ip_address(), device_third.get_ip_address()
    )

    print(packet_one)  # 'Hello, Device 2! from 192.168.0.1 to 192.168.0.2'
    print(packet_two)  # 'Hello, Device 3! from 192.168.0.1 to 192.168.0.3'

    # Send response packets
    response_packet_one = device_second.send_packet(
        "Hello, Device 1!", device_first.get_ip_address()
    )
    print(response_packet_one)  # 'Hello, Device 1! from 192.168.0.2 to 192.168.0.1'
    response_packet_two = device_third.send_packet(
        "Hello, Device 1!", device_first.get_ip_address()
    )
    print(response_packet_two)  # 'Hello, Device 1! from 192.168.0.3 to 192.168.0.1'

    # Receive packets
    device_second.receive_packet(packet_one)  # Should work
    device_second.receive_packet(
        response_packet_one
    )  # Should not work (destination is device_first)

    print(device_second.get_packet_history())  # [packet_one]

    device_first.receive_packet(response_packet_one)  # Should work
    device_first.receive_packet(response_packet_two)  # Should work

    print(
        device_first.get_packet_history()
    )  # [response_packet_one, response_packet_two]

    # Validate IP addresses
    ip_addr_valid_first = "192.168.0.1"
    ip_addr_valid_second = "178.142.204.254"
    ip_addr_valid_third = "255.255.255.255"  # Valid edge case

    ip_addr_invalid_first = "192.168.0.256"  # Invalid fourth octet
    ip_addr_invalid_second = "192.168.0"  # Missing octet
    ip_addr_invalid_third = "236,78.0.1"  # Comma instead of dot
    ip_addr_invalid_fourth = "google.com"  # Domain name instead of IP address

    print(validate_ip_simplified(ip_addr_valid_first))  # True
    print(validate_ip_simplified(ip_addr_valid_second))  # True
    print(validate_ip_simplified(ip_addr_valid_third))  # True

    print(validate_ip_simplified(ip_addr_invalid_first))  # False
    print(validate_ip_simplified(ip_addr_invalid_second))  # False
    print(validate_ip_simplified(ip_addr_invalid_third))  # False
    print(validate_ip_simplified(ip_addr_invalid_fourth))  # False
