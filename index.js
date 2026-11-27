// Simple module tested in CI (practice 6: cache test)
function greet(name) {
  return `Hello, ${name}!`;
}

function sum(a, b) {
  return a + b;
}

module.exports = { greet, sum };
