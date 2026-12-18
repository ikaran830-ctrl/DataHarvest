from app.services.change_detector import ChangeDetector

detector = ChangeDetector()

# Test 1: Unchanged content
old_content = "Welcome to DataHarvest"
new_content = "Welcome to DataHarvest"

print("TEST 1: Unchanged Content")
print(detector.detect_change(old_content, new_content))


# Test 2: Changed content
old_content = "Welcome to DataHarvest"
new_content = "Welcome to DataHarvest Platform"

print("\nTEST 2: Changed Content")
print(detector.detect_change(old_content, new_content))


# Test 3: Completely different content
old_content = "DataHarvest Version 1"
new_content = "DataHarvest Version 2 with new features"

print("\nTEST 3: Completely Different Content")
print(detector.detect_change(old_content, new_content))