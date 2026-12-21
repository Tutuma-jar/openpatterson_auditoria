from vec import *
for g,c in calls('CtlLoadSchemeAltered'):
    print(g, c['paso'], c['args'], c['ret'])
tally('CtlAxisSetStick', {'stick!=default (efecto)': lambda c: True, 'invert=1': lambda c: c['args']['invert']==1})
tally('CtlDigitalSetButtons', {'invert=1': lambda c: c['args']['invert']==1})
for g,c in calls('CtlAxisSetStick'): print(g,c['paso'],c['args'])
for g,c in calls('CtlDigitalSetButtons'): print(g,c['paso'],c['args'], len(c['memlist']))
