# Testing Guide - Gym Finder Kathmandu

## Pre-Testing Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Initialize database with sample data
python gym_init.py

# 3. Start the application
python run.py
```

Application URL: http://localhost:5000

---

## Test Cases

### 1. User Registration Tests

#### Test 1.1: Successful Registration
1. Click "Register" in navbar
2. Fill form with valid data:
   - Username: `john_doe`
   - Email: `john@example.com`
   - Password: `SecurePass123`
   - Confirm Password: `SecurePass123`
   - Full Name: `John Doe`
3. Click "Create Account"
4. **Expected**: Success message, redirect to login

#### Test 1.2: Duplicate Username
1. Register with username `testuser`
2. Try to register again with same username
3. **Expected**: Error message "Username already exists"

#### Test 1.3: Invalid Email
1. Enter email without @ symbol
2. Try to register
3. **Expected**: Error message "valid email address"

#### Test 1.4: Password Mismatch
1. Enter password: `Pass123`
2. Enter confirm: `Pass456`
3. **Expected**: Error message "Passwords do not match"

#### Test 1.5: Short Password
1. Enter password: `abc`
2. **Expected**: Error message "at least 6 characters"

---

### 2. Login/Authentication Tests

#### Test 2.1: Successful Login
1. Go to login page
2. Enter registered credentials
3. Click "Login"
4. **Expected**: Successful login, redirect to home with success message

#### Test 2.2: Invalid Credentials
1. Enter wrong username or password
2. **Expected**: Error message "Invalid username or password"

#### Test 2.3: Remember Me
1. Check "Remember me" checkbox
2. Login successfully
3. Close browser (or clear cookies)
4. Reopen site
5. **Expected**: Still logged in (session persisted)

#### Test 2.4: Logout
1. Login to account
2. Click profile dropdown → "Logout"
3. **Expected**: Success message, redirected to home, logged out

#### Test 2.5: Protected Routes
1. Logout completely
2. Try to access /gym/favorites
3. **Expected**: Redirect to login with message "Please log in"

---

### 3. Gym Browsing Tests

#### Test 3.1: Home Page Display
1. Go to http://localhost:5000/
2. **Expected**: Hero section visible with search bar, 6 gym cards displayed

#### Test 3.2: Pagination
1. On home page, scroll to bottom
2. Click "Next" in pagination
3. **Expected**: New page (2) of gyms displayed

#### Test 3.3: Gym Details
1. Click "View Details" on any gym
2. **Expected**: Detailed gym page with all information (address, phone, hours, facilities, reviews)

#### Test 3.4: Facilities Display
1. On gym detail page, check facilities section
2. **Expected**: Facilities shown as badges

---

### 4. Search Tests

#### Test 4.1: Search by Gym Name
1. Go to home page
2. Search for "Gold Gym"
3. **Expected**: Only "Gold Gym Kathmandu" displayed

#### Test 4.2: Search by Location
1. Search for "Thamel"
2. **Expected**: All gyms in Thamel displayed

#### Test 4.3: No Results
1. Search for "xyz123gym"
2. **Expected**: "No gyms found" message

#### Test 4.4: Case Insensitive
1. Search for "GOLD GYM" (uppercase)
2. **Expected**: Results found (case-insensitive search)

---

### 5. Review & Rating Tests

#### Test 5.1: Add Review (Logged In)
1. Go to gym detail page (logged in)
2. Click stars to rate (e.g., 4 stars)
3. Enter comment: "Great gym!"
4. Click "Submit Review"
5. **Expected**: Success message, review displayed below

#### Test 5.2: Edit Review
1. Add a review (as above)
2. Go back to same gym
3. Change rating and comment
4. Click "Update Review"
5. **Expected**: Review updated with new data

#### Test 5.3: Delete Review
1. Add a review
2. Click "Delete Review" button
3. **Expected**: Review removed

#### Test 5.4: Review Without Login
1. Logout completely
2. Go to gym detail page
3. **Expected**: Review form replaced with "Login to leave a review"

#### Test 5.5: Rating Display
1. Add review with 5 stars
2. Check gym detail page
3. **Expected**: 5 yellow stars shown in rating display

---

### 6. Favorites Tests

#### Test 6.1: Add to Favorites
1. Go to gym detail page (logged in)
2. Click "Add to Favorites"
3. **Expected**: Button changes to "Remove from Favorites", success message

#### Test 6.2: Remove from Favorites
1. After adding favorite (as above)
2. Click "Remove from Favorites"
3. **Expected**: Button changes back to "Add to Favorites"

#### Test 6.3: View Favorites Page
1. Add 2-3 favorite gyms
2. Click "Favorites" in navbar
3. **Expected**: All favorite gyms displayed in a list

#### Test 6.4: Remove from Favorites Page
1. On favorites page, click "Remove" button on a gym
2. **Expected**: Gym removed from favorites list

#### Test 6.5: Favorites Without Login
1. Logout
2. Try to click favorite button
3. **Expected**: Redirect to login

---

### 7. User Profile Tests

#### Test 7.1: View Profile
1. Login to account
2. Click profile dropdown → "Profile"
3. **Expected**: Profile page shows username, email, member since date

#### Test 7.2: Statistics Display
1. Add 2 favorites and 1 review
2. Go to profile
3. **Expected**: Shows "2 Favorites" and "1 Reviews"

#### Test 7.3: Quick Links
1. On profile page
2. **Expected**: Links to "View My Favorites" and "Logout" present

---

### 8. Flash Messages Tests

#### Test 8.1: Success Messages
1. Register → "Registration successful"
2. Login → "Welcome back, [username]!"
3. Add review → "Review added! Thank you"
4. **Expected**: All messages display and auto-dismiss after 3 seconds

#### Test 8.2: Error Messages
1. Try to register with existing username
2. **Expected**: Error message in red alert

#### Test 8.3: Info Messages
1. Logout
2. **Expected**: Info message "You have been logged out"

---

### 9. Responsive Design Tests

#### Test 9.1: Mobile View (320px)
1. Open DevTools (F12)
2. Set mobile device (iPhone SE)
3. **Expected**: All content readable, no horizontal scroll

#### Test 9.2: Tablet View (768px)
1. Set tablet view
2. **Expected**: Layout adjusts, 2-column gym cards

#### Test 9.3: Desktop View (1920px)
1. Maximize browser
2. **Expected**: 3-column gym cards, full search bar width

---

### 10. Navigation Tests

#### Test 10.1: Navbar Links
1. Test all navbar links work correctly
2. **Expected**: All links lead to correct pages

#### Test 10.2: Footer Links
1. Click any footer link
2. **Expected**: Proper navigation

#### Test 10.3: Logo Navigation
1. Click gym finder logo from any page
2. **Expected**: Return to home page

---

### 11. Security Tests

#### Test 11.1: Password Hashing
1. Register with password: `MyPassword123`
2. Open database (gym_finder.db)
3. Check user table
4. **Expected**: Password is hashed, not plain text

#### Test 11.2: SQL Injection
1. Try search with: `" OR "1"="1`
2. **Expected**: Safe search, no errors

#### Test 11.3: Session Expiry
1. Login
2. Wait 24 hours (or modify session timeout)
3. **Expected**: Session expires, requires re-login

---

### 12. Database Tests

#### Test 12.1: 10 Gyms Present
1. Go to home page
2. Click through all pages
3. **Expected**: All 10 gyms visible:
   - Gold Gym Kathmandu
   - Muscle House Gym
   - Fitness First Nepal
   - Iron Pit Training Center
   - Yoga & Wellness Studio
   - Power Gym Bhaktapur
   - Elite Sports Club
   - CrossFit Kathmandu
   - Strength Lab
   - Fitness Hub Kathmandu

#### Test 12.2: Gym Details Correct
1. Check gym details for "Gold Gym Kathmandu"
2. **Expected**: All details present:
   - Location: Thamel
   - Phone: +977-1-4700123
   - Price: Rs. 3500/month
   - Hours: 6:00 AM - 10:00 PM
   - Facilities listed
   - Description present

---

## Performance Tests

### Test 13.1: Page Load Time
1. Open home page
2. Check browser DevTools
3. **Expected**: Load time < 2 seconds

### Test 13.2: Search Performance
1. Search for gyms
2. **Expected**: Results < 500ms

---

## Bug Report Template

If you find any issues:

```
**Bug Title**: [Brief description]
**Severity**: [Critical/High/Medium/Low]
**Steps to Reproduce**:
1. 
2. 
3. 

**Expected Result**: 
[What should happen]

**Actual Result**: 
[What happens instead]

**Browser/Device**: 
[Chrome/Firefox/Safari, desktop/mobile]

**Screenshot**: 
[If applicable]
```

---

## Test Summary Checklist

- [ ] All 12 features tested
- [ ] No SQL injection vulnerabilities
- [ ] Mobile responsive
- [ ] Password hashing verified
- [ ] Session management working
- [ ] All 10 gyms present
- [ ] Search functionality accurate
- [ ] Reviews system working
- [ ] Favorites tracking accurate
- [ ] Flash messages displaying
- [ ] Navigation complete
- [ ] No console errors

---

**Testing Status**: Ready ✓
**Last Updated**: February 2026
