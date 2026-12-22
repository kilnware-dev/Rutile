"""Small registry fixture tests; run with python -m unittest discover -s tools/vkgen."""
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from generate import enum_names, generate


class GeneratorTests(unittest.TestCase):
    def test_enumerators(self):
        names = enum_names(
            "VkStructureType",
            ["VK_STRUCTURE_TYPE_APPLICATION_INFO", "VK_STRUCTURE_TYPE_FOO_KHR"],
            ["KHR"],
        )
        self.assertEqual(names["VK_STRUCTURE_TYPE_APPLICATION_INFO"], "eApplicationInfo")
        self.assertEqual(names["VK_STRUCTURE_TYPE_FOO_KHR"], "eFooKHR")
        self.assertEqual(
            enum_names("VkImageUsageFlagBits", ["VK_IMAGE_USAGE_TRANSFER_DST_BIT"], [])[
                "VK_IMAGE_USAGE_TRANSFER_DST_BIT"
            ],
            "eTransferDst",
        )

    def test_structure_constructor_and_dynamic_command(self):
        registry = ET.fromstring("""
        <registry>
          <tags><tag name="KHR"/></tags>
          <types>
            <type category="define">#define <name>VK_HEADER_VERSION</name> 372</type>
            <type category="define">#define <name>VK_HEADER_VERSION_COMPLETE</name> VK_MAKE_API_VERSION(0, 1, 4, VK_HEADER_VERSION)</type>
            <type category="enum" name="VkStructureType"/>
            <type category="struct" name="VkExample">
              <member values="VK_STRUCTURE_TYPE_SPECIAL_ALIAS_KHR"><type>VkStructureType</type> <name>sType</name></member>
              <member>const <type>void</type>* <name>pNext</name></member>
              <member><type>uint32_t</type> <name>flags</name></member>
            </type>
          </types>
          <enums name="VkStructureType" type="enum">
            <enum name="VK_STRUCTURE_TYPE_SPECIAL" value="42"/>
            <enum name="VK_STRUCTURE_TYPE_SPECIAL_ALIAS_KHR" alias="VK_STRUCTURE_TYPE_SPECIAL"/>
          </enums>
          <commands>
            <command>
              <proto><type>void</type> <name>vkExample</name></proto>
              <param>const <type>VkExample</type>* <name>info</name></param>
            </command>
          </commands>
          <feature api="vulkan" name="VK_VERSION_1_0">
            <require><type name="VkStructureType"/><type name="VkExample"/><command name="vkExample"/></require>
          </feature>
        </registry>
        """)
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            generate(registry, output)
            core = (output / "core.cb").read_text()
            self.assertIn("eSpecialAliasKHR = 42", core)
            self.assertIn("StructureType sType;\n    void* pNext;\n    u32 flags;", core)
            self.assertIn("fn Example(mut this)\n        : this.sType = vk::StructureType::eSpecialAliasKHR {}", core)
            self.assertIn('export using PFN_Example = (extern "system" fn(Example*) -> void)*;', core)
            self.assertIn('export extern "system" dynamic fn vkExample(Example* info) -> void;', core)
            self.assertIn("Vulkan registry version: 1.4.372", core)


if __name__ == "__main__":
    unittest.main()
