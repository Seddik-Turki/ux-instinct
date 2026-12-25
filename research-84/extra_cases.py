import followup,common,tasks,sys
common.plan=tasks.plan=followup.plan
if sys.argv[1]=='inspect':common.run(common.inspect,'.dom')
elif sys.argv[1]=='test':tasks.run_cases()
