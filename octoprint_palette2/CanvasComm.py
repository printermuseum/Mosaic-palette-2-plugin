import octoprint.server
class CanvasComm:
    def __init__(self, plugin):
        self._plugin_manager = plugin._plugin_manager
        self._register_message_receiver()
        self.plugin = plugin

    def _register_message_receiver(self):
        version = octoprint.server.VERSION
        version = version.split('.')
        if version[1] > 3:
            self._plugin_manager.register_message_receiver(self._on_message_v1_4)
        else:
            self._plugin_manager.register_message_receiver(self._on_message)

    def _on_message_v1_4(self, plugin, data, permissions=None):
        if plugin == 'canvas-plugin':
            if data == 'connect':
                self.plugin.palette.connectOmega(None)
            elif data == 'disconnect':
                self.plugin.palette.disconnect()
        pass

    def _on_message(self, plugin, data):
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