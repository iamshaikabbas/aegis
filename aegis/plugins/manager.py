def resolve(
    self,
    analysis: UserAnalysis,
) -> Plugin:

    print("\n================ REGISTERED ================")

    for name, plugin in self._plugins.items():
        print(name)
        print(type(plugin))
        print(hasattr(plugin, "can_handle"))
        print("--------------------------------")

    for plugin in self._plugins.values():

        if not hasattr(plugin, "can_handle"):
            continue

        if plugin.can_handle(analysis):
            return plugin

    return self._plugins["general"]