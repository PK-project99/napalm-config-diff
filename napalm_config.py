from napalm import get_network_driver
driver = get_network_driver("iosxr")



try:
    device = driver(hostname="HOSTNAME", username="USERNAME", password="PASSWORD")
    device.open()

    current_running_config = device.get_config()


    device.load_merge_candidate(filename="desired_config.txt")

    difference= device.compare_config()
    print(difference)

    device.discard_config()


except Exception as e:
    print(e)


finally:
    device.close()
