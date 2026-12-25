# Tested with ranger 1.7.2
#
# This plugin creates a bunch of keybindings used to mount and unmount
# the devices using pmount(1).
#
# (multiple partitions): alt+m <letter> <digit>  : mount /dev/sd<letter><digit>
# (one partition):       alt+m <letter>          : mount /dev/sd<letter>1
# (no partitions):       alt+m <letter>          : mount /dev/sd<letter>
#
# (multiple partitions): alt+M <letter> <digit>  : unmount /dev/sd<letter><digit>
# (one partition):       alt+M <letter>          : unmount /dev/sd<letter>1
# (no partitions):       alt+M <letter>          : unmount /dev/sd<letter>
#
# alt+n : list the devices


import subprocess
import ranger.api

MOUNT_KEY = '<alt>m'
UMOUNT_KEY = '<alt>M'
LIST_MOUNTS_KEY = '<alt>n'
original_hook = ranger.api.hook_init


def hook_init(fm):
    fm.execute_console(f"map {LIST_MOUNTS_KEY} shell -p lsblk")

    diskcmd = "lsblk -lno NAME | awk '!/[1-9]/ {sub(/sd/, \"\"); print}'"
    disks = subprocess.check_output(
        diskcmd, shell=True).decode('utf-8').replace('\r', '').replace('\n', '')

    for disk in disks:
        partcmd = f"lsblk -lno NAME /dev/sd{disk} | sed 's/sd{disk}//' | tail -n 1"

        try:
            numparts = int(subprocess.check_output(
                partcmd, shell=True).decode('utf-8').replace('\r', '').replace('\n', ''))
        except ValueError:
            numparts = 0

        if numparts == 0:
            # no partition, mount the whole device
            fm.execute_console(
                f"map {MOUNT_KEY}{disk} chain shell pmount sd{disk}; cd /media/sd{disk}"
            )
            fm.execute_console(f"map {UMOUNT_KEY}{disk} chain cd; chain shell pumount sd{disk}")

        elif numparts == 1:
            # only one partition, mount the partition
            fm.execute_console(
                f"map {MOUNT_KEY}{disk} chain shell pmount sd{disk}1; cd /media/sd{disk}1"
            )
            fm.execute_console(f"map {UMOUNT_KEY}{disk} chain cd; shell pumount sd{disk}1")

        else:
            # use range start 1, /dev/sd{device}0 doesn't exist
            for part in range(1, numparts + 1):
                fm.execute_console(
                    f"map {MOUNT_KEY}{disk}{part} "
                    f"chain shell pmount sd{disk}{part}; cd /media/sd{disk}{part}"
                )
                fm.execute_console(
                    f"map {UMOUNT_KEY}{disk}{part} chain cd; shell pumount sd{disk}{part}"
                )

    return original_hook(fm)


ranger.api.hook_init = hook_init
