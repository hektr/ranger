# Tested with ranger 1.7.2
#
# This plugin creates a bunch of keybindings used to mount and unmount
# the devices using pmount(1).
#
# alt+m       <letter>            <digit>: mount /dev/sd<letter><digit>
# alt+m       <uppercase letter>         : mount /dev/sd<letter>
# alt+shift+m <letter>            <digit>: unmount /dev/sd<letter><digit>
# alt+shift+m <uppercase letter>         : unmount /dev/sd<letter>
# alt+shift+n                            : list the devices


import ranger.api

MOUNT_KEY = '<alt>m'
UMOUNT_KEY = '<alt>M'
LIST_MOUNTS_KEY = '<alt>N'


original_hook = ranger.api.hook_init


def hook_init(fm):
    fm.execute_console(f"map {LIST_MOUNTS_KEY} shell -p lsblk")
    for disk in "abcdefgh":
        fm.execute_console(
            f"map {MOUNT_KEY}{disk.upper()} chain shell pmount sd{disk}; cd /media/sd{disk}"
        )
        fm.execute_console(
            f"map {UMOUNT_KEY}{disk.upper()} chain cd; chain shell pumount sd{disk}")

        for part in "123456789":
            fm.execute_console(
                f"map {MOUNT_KEY}{disk}{part} "
                f"chain shell pmount sd{disk}{part}; cd /media/sd{disk}{part}"
            )
            fm.execute_console(
                f"map {UMOUNT_KEY}{disk}{part} chain cd; shell pumount sd{disk}{part}"
            )

    return original_hook(fm)


ranger.api.hook_init = hook_init
