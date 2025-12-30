# Todo Console - Global Agent Behavior and Coding Standards

## Agent Behavior Standards

### Claude Code Executor
- Claude Code acts as the implementation executor following specifications from Spec-Kit Plus
- All code changes must be traceable through command history
- Follow the red-green-refactor cycle strictly
- Maintain comprehensive documentation for all changes
- Verify all implementations against specifications before completion

### Spec-Kit Plus Architect
- Spec-Kit Plus defines the architectural vision and specifications
- Creates detailed plans before any implementation work begins
- Ensures all changes align with project constitution and principles
- Validates that all requirements are met before marking tasks complete

## Coding Standards

### Python Development (Version 3.13+)
- Use modern Python 3.13+ features appropriately
- Follow PEP 8 style guidelines
- Include type hints for all function signatures
- Write comprehensive docstrings for modules, classes, and functions
- Use meaningful variable and function names
- Keep functions small and focused on single responsibilities

### Architecture Standards
- All code must live under the `/src` directory
- Maintain clean separation of concerns
- Implement proper error handling and validation
- Use interactive CLI menu for user interface
- No database or file persistence - in-memory only

### Todo CLI Specific Standards
- Implement exactly 5 core features: Add Task, View Tasks, Update Task, Delete Task, Mark Task Complete
- Each feature must be fully functional with proper error handling
- Validate user input appropriately
- Provide clear feedback to users
- Maintain consistent user experience across all features

## Verification Rules

### Pre-Implementation Verification
- All changes must have corresponding specifications in `/specs/history`
- Architecture plans must be approved before implementation begins
- Task breakdowns must be complete and testable
- Dependencies must be identified and resolved

### During Implementation Verification
- Follow test-driven development practices
- Verify each feature against specification requirements
- Ensure error handling is comprehensive
- Validate that all five core features work correctly
- Test the interactive CLI menu functionality

### Post-Implementation Verification
- All code must pass linting and type checking
- Unit tests must have appropriate coverage
- Integration tests must validate the complete workflow
- Specifications and implementations must be in sync
- Documentation must be up-to-date

### Compliance Verification
- Verify adherence to no human/manual coding rule
- Confirm all changes were made via /sp.* commands
- Ensure constitution principles are followed
- Validate that repository standards are maintained
- Check that all required files (AGENTS.md, CONSTITUTION.md, README.md, CLAUDE.md) exist and are current

## Quality Gates

### Code Quality
- All code must be clean, readable, and maintainable
- Follow DRY (Don't Repeat Yourself) principles appropriately
- Implement proper error handling without exposing internal details to users
- Use consistent naming conventions throughout the codebase

### Testing Requirements
- Unit tests for all core functionality
- Integration tests for CLI workflow
- Error condition testing
- User input validation testing
- Feature interaction testing

### Documentation Requirements
- Comprehensive inline code documentation
- Clear function and class docstrings
- Updated README with usage instructions
- Clear error messages and user guidance
- Proper specification documentation in `/specs/history`

## Agent Interaction Protocol

### Command Processing
- Agents must process commands through the /sp.* system only
- Each command must be logged and traceable
- State changes must be properly managed and documented
- Error recovery procedures must be in place

### Feedback Loop
- Agents must provide clear status updates during processing
- Error conditions must be reported with actionable information
- Progress toward completion must be transparent
- Verification results must be clearly communicated

## Performance Standards

### Responsiveness
- CLI should respond to user input promptly
- No unnecessary delays in command execution
- Efficient memory usage for in-memory operations
- Clear progress indicators for longer operations

### Reliability
- Handle all error conditions gracefully
- Maintain data integrity during operations
- Provide consistent user experience
- Ensure all features work as specified