from pathlib import Path
import re

def read_legacy_code():
    """Read the Python 2.x legacy code"""
    try:
        code_path = Path('legacy_code_2x.py')
        if not code_path.exists():
            print(f"❌ Error: {code_path} not found")
            return None
            
        return code_path.read_text()
    except Exception as e:
        print(f"❌ Error reading legacy code: {str(e)}")
        return None

def write_refactored_code(content):
    """Write the refactored Python 3.x code"""
    try:
        # First validate dependencies
        if not validate_dependencies(content):
            print("❌ Error: Dependencies in refactored code don't match requirements.txt")
            return False
            
        output_path = Path('new_code_3x.py')
        output_path.write_text(content)
        return True
    except Exception as e:
        print(f"❌ Error writing refactored code: {str(e)}")
        return False

def extract_code_sections(analysis):
    """Extract code and dependencies from analysis"""
    try:
        code_content = None
        deps_content = None
        
        sections = analysis.split('```')
        for section in sections:
            if section.startswith('python'):
                code_content = section.split('\n', 1)[1]
            elif 'Dependencies needed:' in section:
                deps_content = section
                
        return code_content, deps_content
    except Exception as e:
        print(f"❌ Error extracting code sections: {str(e)}")
        return None, None

def get_requirements():
    """Read and parse requirement_3x.txt"""
    try:
        req_path = Path('requirement_3x.txt')
        if not req_path.exists():
            return None
            
        requirements = {}
        content = req_path.read_text()
        
        # Parse package requirements
        for line in content.split('\n'):
            if line.startswith('#') or not line.strip():
                continue
            if '>=' in line:
                pkg = line.split('>=')[0].strip()
                requirements[pkg.lower()] = True
                
        return requirements
    except Exception as e:
        print(f"❌ Error reading requirement_3x.txt: {str(e)}")
        return None

def validate_dependencies(code_content):
    """Validate that code only uses dependencies from requirement_3x.txt"""
    try:
        requirements = get_requirements()
        if not requirements:
            return False
            
        # Extract imports from code
        import_pattern = r'^import\s+(\w+)|^from\s+(\w+)'
        imports = set()
        
        for line in code_content.split('\n'):
            match = re.match(import_pattern, line.strip())
            if match:
                module = match.group(1) or match.group(2)
                if '.' in module:
                    module = module.split('.')[0]
                imports.add(module.lower())
        
        # Check each import against requirements
        for imp in imports:
            # Skip standard library modules
            if imp in ['urllib', 'http', 'html', 'io', 'threading', 'queue', 'configparser', 'pickle']:
                continue
            if imp not in requirements:
                print(f"❌ Warning: Import '{imp}' not found in requirement_3x.txt")
                return False
                
        return True
    except Exception as e:
        print(f"❌ Error validating dependencies: {str(e)}")
        return False 