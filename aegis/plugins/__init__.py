from aegis.plugins.ai.plugin import AIPlugin
from aegis.plugins.general.plugin import GeneralPlugin
from aegis.plugins.leetcode.plugin import LeetCodePlugin
from aegis.plugins.manager import plugin_manager
from aegis.plugins.math.plugin import MathPlugin
from aegis.plugins.programming.plugin import ProgrammingPlugin
from aegis.plugins.ece.plugin import ECEPlugin

plugin_manager.register(GeneralPlugin())
plugin_manager.register(ProgrammingPlugin())
plugin_manager.register(LeetCodePlugin())
plugin_manager.register(AIPlugin())
plugin_manager.register(MathPlugin())
plugin_manager.register(ECEPlugin())