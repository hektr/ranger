# This plugin adds opened files to `fasd`


import subprocess

import ranger.api
from ranger.ext.spawn import check_output


original_hook = ranger.api.hook_init


def hook_init(fm):
    def fasd_add():
        for fobj in fm.thistab.get_selection():
            try:
                check_output(['fasd', '--add', fobj.path])
            except subprocess.CalledProcessError:
                pass
    fm.signal_bind('execute.before', fasd_add)
    return original_hook(fm)


ranger.api.hook_init = hook_init
