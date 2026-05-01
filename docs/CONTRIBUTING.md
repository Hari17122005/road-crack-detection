# Contributing Guide

We welcome contributions! Please follow these guidelines.

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Respect intellectual property

## Getting Started

1. Fork the repository
2. Clone your fork
3. Create a feature branch: `git checkout -b feature/amazing-feature`
4. Make changes and test
5. Commit: `git commit -m 'Add amazing feature'`
6. Push: `git push origin feature/amazing-feature`
7. Open a Pull Request

## Development Setup

```bash
# Clone and setup
git clone https://github.com/yourusername/road-crack-detection.git
cd road-crack-detection

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dev dependencies
pip install -r requirements.txt
pip install pytest black flake8 pylint
```

## Code Style

Follow PEP 8:

```bash
# Format code
black src/ app/ scripts/

# Check style
flake8 src/ app/ scripts/

# Lint
pylint src/ app/ scripts/
```

## Writing Tests

```bash
# Run tests
pytest tests/

# With coverage
pytest --cov=src tests/
```

## Commit Messages

- Use clear, descriptive messages
- Start with a verb: "Add", "Fix", "Update", etc.
- Example: `Add ESP32 camera reconnection logic`

## Pull Request Process

1. Update README.md if needed
2. Update documentation
3. Add tests for new features
4. Ensure all tests pass
5. Update CHANGELOG

## Issues

- Report bugs with reproducible steps
- Suggest features with use cases
- Check existing issues first

## Questions?

Contact: contact@example.com
