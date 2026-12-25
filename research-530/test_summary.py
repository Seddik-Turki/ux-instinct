from summarize import summarize_bucket,summarize
def row(n,k):
 return dict(candidates=10,scored=n,low=k,actions=k)
a=row(10,2)
dummy=[dict(control=a,skill=row(n,k)) for n,k in [(10,1),(5,1),(4,1),(0,None)]]
test=summarize_bucket('fixture',390,dummy)
assert test['lower_equal_higher']==[1,1,1] and test['matched']==3 and test['missing']==1
assert test['control']['scored']==30 and test['skill']['scored']==19
assert test['control']['flag_rate']==.2 and test['skill']['flag_rate']==3/19
empty=summarize_bucket('fixture',390,dummy[-1:])
assert empty['skill']['flag_rate'] is None and empty['control']['flag_rate'] is None
try:summarize({},None)
except ValueError:pass
else:raise AssertionError('Incomplete study accepted')
print('Paired aggregation and missing data checks passed')
