#!/usr/bin/env python3
"""
Test runner script for the Library Management System
Run this script to execute all tests with coverage reporting
"""

import subprocess
import sys
import os

def run_tests():
    """Run all tests with coverage"""
    print("🧪 Running Library Management System Tests")
    print("=" * 50)
    
    # Basic test run
    print("\n📋 Running all tests...")
    result = subprocess.run([
        sys.executable, "-m", "pytest", 
        "-v", 
        "--tb=short",
        "--color=yes"
    ], cwd=os.path.dirname(os.path.abspath(__file__)))
    
    if result.returncode == 0:
        print("\n✅ All tests passed!")
    else:
        print("\n❌ Some tests failed!")
        return result.returncode
    
    # Run with coverage
    print("\n📊 Running tests with coverage...")
    coverage_result = subprocess.run([
        sys.executable, "-m", "pytest",
        "--cov=app",
        "--cov-report=html",
        "--cov-report=term",
        "-v"
    ], cwd=os.path.dirname(os.path.abspath(__file__)))
    
    if coverage_result.returncode == 0:
        print("\n✅ Coverage report generated!")
        print("📁 HTML coverage report available in 'htmlcov' directory")
    
    return result.returncode

def run_specific_tests():
    """Run specific test categories"""
    print("\n🔍 Available test categories:")
    print("1. Database tests (test_database.py)")
    print("2. Route tests (test_routes.py)")  
    print("3. Integration tests (test_integration.py)")
    print("4. All tests")
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    test_files = {
        '1': 'test_database.py',
        '2': 'test_routes.py',
        '3': 'test_integration.py',
        '4': '.'
    }
    
    if choice in test_files:
        test_target = test_files[choice]
        print(f"\n🏃 Running {test_target}...")
        
        result = subprocess.run([
            sys.executable, "-m", "pytest",
            test_target,
            "-v",
            "--tb=short",
            "--color=yes"
        ], cwd=os.path.dirname(os.path.abspath(__file__)))
        
        return result.returncode
    else:
        print("❌ Invalid choice!")
        return 1

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--specific":
        exit_code = run_specific_tests()
    else:
        exit_code = run_tests()
    
    sys.exit(exit_code)