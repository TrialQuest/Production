__version__ = "1.0.0"

#For learning and small projects, from .db import * is fine.
#For interview projects and production code, explicit imports are preferred.
#from .db import *    then all of functions becomes available
# except Functions starting with _ are treated as private. eg. def _helper():

from .db import (
    create_table,
    save_chat,
    get_chat_history,
    get_connection
)

