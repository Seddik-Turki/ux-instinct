"""Increase only task data volume and content in the real app."""
from pathlib import Path
from experiment import original
from bundle import build
p='src/features/tasks/data/tasks.ts'
data=original(p)
i=data.index("export const tasks")
s=data[:i]+"""const subjects = [
 'Investigate missing invoice after a seat upgrade',
 'Restore team access after single sign-on migration',
 'Fix duplicate charges on plan renewal',
 'Review export failure for international addresses',
 'Verify a delayed password reset message',
 'Correct the shipping address before dispatch',
 'Reconcile a refunded order with the monthly statement',
 'Check keyboard navigation on the billing form',
 'Resolve checkout error after coupon expiry',
 'Compare shipment tracking events across time zones',
]
export const tasks = Array.from({ length: 10000 }, (_, index) => {"""+data[data.index('  const statuses'):]
s=s.replace('id: '+chr(96)+'TASK-'+chr(36)+'{faker.number.int({ min: 1000, max: 9999 })}'+chr(96),"id: 'TASK-' + (10000 + index)").replace('faker.lorem.sentence({ min: 5, max: 15 })',"subjects[index % subjects.length] + ' · Case ' + (index + 1)").replace('faker.lorem.paragraph({ min: 1, max: 3 })',"'Example support case'")
Path('support.ts').write_bytes(s.encode())
for name in ['original','final']:build(name+'-large')
