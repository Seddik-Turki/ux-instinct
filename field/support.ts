import { faker } from '@faker-js/faker'

// Set a fixed seed for consistent data generation
faker.seed(12345)

const subjects = [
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
export const tasks = Array.from({ length: 10000 }, (_, index) => {  const statuses = [
    'todo',
    'in progress',
    'done',
    'canceled',
    'backlog',
  ] as const
  const labels = ['bug', 'feature', 'documentation'] as const
  const priorities = ['low', 'medium', 'high'] as const

  return {
    id: 'TASK-' + (10000 + index),
    title: subjects[index % subjects.length] + ' · Case ' + (index + 1),
    status: faker.helpers.arrayElement(statuses),
    label: faker.helpers.arrayElement(labels),
    priority: faker.helpers.arrayElement(priorities),
    createdAt: faker.date.past(),
    updatedAt: faker.date.recent(),
    assignee: faker.person.fullName(),
    description: 'Example support case',
    dueDate: faker.date.future(),
  }
})
