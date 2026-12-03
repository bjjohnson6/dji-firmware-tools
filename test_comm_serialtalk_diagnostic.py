import unittest
from unittest.mock import patch

from comm_serialtalk_test import find_correct_device


class FakeEndpoint:
    def __init__(self, address=0x81, attributes=2, packet_size=512):
        self.bEndpointAddress = address
        self.bmAttributes = attributes
        self.wMaxPacketSize = packet_size


class FakeInterface:
    def __init__(self, number, interface_class, subclass, protocol=0):
        self.bInterfaceNumber = number
        self.bAlternateSetting = 0
        self.bInterfaceClass = interface_class
        self.bInterfaceSubClass = subclass
        self.bInterfaceProtocol = protocol
        self.endpoints = []

    def __iter__(self):
        return iter(self.endpoints)


class FakeConfig:
    def __init__(self, interfaces, value=1, description_index=1):
        self.interfaces = interfaces
        self.bConfigurationValue = value
        self.iConfiguration = description_index

    def __iter__(self):
        return iter(self.interfaces)


class FakeDevice:
    def __init__(self, configs, vid=0x070A, pid=0x4026):
        self.configs = configs
        self.idVendor = vid
        self.idProduct = pid
        self.bNumConfigurations = len(configs)

    def __iter__(self):
        return iter(self.configs)


class DiagnosticInterfaceTests(unittest.TestCase):

    @patch("usb.util.get_string")
    def test_mass_storage_not_selected_as_dji_bulk(self, mock_get_string):
        mock_get_string.return_value = "mass_storage"

        intf = FakeInterface(
            number=0,
            interface_class=0x08,
            subclass=0x06,
            protocol=0x50
        )

        dev = FakeDevice([FakeConfig([intf])])

        result = find_correct_device([dev])

        self.assertIsNone(result)

    @patch("usb.util.get_string")
    def test_dji_bulk_interface_selected(self, mock_get_string):
        mock_get_string.return_value = "mtp_bulk_adb"

        intf = FakeInterface(
            number=1,
            interface_class=0xFF,
            subclass=0x43,
            protocol=0
        )

        dev = FakeDevice([FakeConfig([intf])])

        result = find_correct_device([dev])

        self.assertIsNotNone(result)

        selected_device, selected_interface = result

        self.assertEqual(selected_device, dev)
        self.assertEqual(selected_interface, intf)
        self.assertEqual(selected_interface.bInterfaceSubClass, 0x43)

    @patch("usb.util.get_string")
    def test_no_usable_interface_returns_none(self, mock_get_string):
        mock_get_string.return_value = "unknown"

        intf = FakeInterface(
            number=0,
            interface_class=0xFF,
            subclass=0x01,
            protocol=0
        )

        dev = FakeDevice([FakeConfig([intf])])

        result = find_correct_device([dev])

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()