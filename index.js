// Simple module tested in CI
function greet(name) {
  return `Hello, ${name}!`;
}

function sum(a, b) {
  return a + b;
}

module.exports = { greet, sum };
