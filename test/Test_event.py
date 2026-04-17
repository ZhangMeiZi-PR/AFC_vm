from File_Cleanner.AFC_vm.utils import Myobserver
# test_event = FileEvent('created', '111')
# print(test_event.event_type)
# print(test_event.path)

# test_handler = Basehandler()
# test_handler.on_created(test_event)
My_handler = Myobserver.Basehandler()


event_test = Myobserver.MyObserver(
    path_to_watch=r'D:\Video Creator\The Naughty Human\Material\image',
    handler=My_handler
)

event_test.run()