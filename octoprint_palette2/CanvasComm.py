
class CanvasComm:
    def __init__(self, plugin):
        self._plugin_manager = plugin._plugin_manager
        self._register_message_receiver()
        self.plugin = plugin

    def _register_message_receiver(self):
        self._plugin_manager.register_message_receiver(self._on_message)

    def _on_message(self, plugin, data, permissions):
        if plugin == 'canvas-plugin':
            if data == 'connect':
                self.plugin.palette.connectOmega(None)
            elif data == 'disconnect':
                self.plugin.palette.disconnect()
        pass

    def send_message(self, data):
        print(data)
        self._plugin_manager.send_plugin_message(plugin="palette2", data=data)
        pass