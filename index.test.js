const { greet, sum } = require('./index');

test('greet returns greeting', () => {
  expect(greet('DevOps')).toBe('Hello, DevOps!');
});

test('sum adds two numbers', () => {
  expect(sum(2, 3)).toBe(5);
});
