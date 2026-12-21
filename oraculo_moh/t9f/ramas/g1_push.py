from vec import *
import collections
print(collections.Counter((c['desde'],c['args']['dir'],c['ret']) for g,c in calls('SetPushDir')))
