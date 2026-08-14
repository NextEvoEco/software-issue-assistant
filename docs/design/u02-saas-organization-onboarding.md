---
meta:
  id: "u02-saas-organization-onboarding"
  title: "UI Design Requirement: SaaS Organization Onboarding"
  version: "1.0"
  status: "draft"
  author: Product Manager
  generate: AI Model
  owner_role: "design-lead"
  created: "2026-08-13"
  updated: "2026-08-13"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  srs: "docs/specs/srs.md"
  interview: "docs/workflow/interviews/srs-i02-saas-organization-onboarding.md"
relations:
  derived_from: "SRS interview (srs-i02)"
---

# UI Design Requirement: SaaS Organization Onboarding

> **Purpose:** 定義 SaaS Organization Onboarding 功能的 UI 元件、交互和狀態。本文件作為 Claude Design 生成 UI/UX 設計的單一真實來源。

---

## 1. Design System Tokens

### 1.1 Color Palette

| Category | Usage                           | Color Variables                              |
| -------- | ------------------------------- | -------------------------------------------- |
| Primary  | Buttons, Links, Active States   | `--color-primary-600`, `--color-primary-500` |
| Success  | Confirmations, Activated Status | `--color-success-600`                        |
| Warning  | Pending States, Cautions        | `--color-warning-500`                        |
| Error    | Errors, Deactivated Status      | `--color-error-600`                          |
| Neutral  | Text, Backgrounds, Borders      | `--color-gray-900`, `--color-gray-50`        |

### 1.2 Typography

| Level   | Usage             | Font Size | Weight | Line Height |
| ------- | ----------------- | --------- | ------ | ----------- |
| H1      | Page Title        | 32px      | 700    | 1.2         |
| H2      | Section Title     | 24px      | 600    | 1.3         |
| H3      | Subsection        | 18px      | 600    | 1.4         |
| Body    | Content           | 16px      | 400    | 1.5         |
| Small   | Labels, Help Text | 14px      | 400    | 1.4         |
| Caption | Secondary Info    | 12px      | 400    | 1.3         |

### 1.3 Spacing

| Tier | Value | Usage             |
| ---- | ----- | ----------------- |
| xs   | 4px   | Micro spacing     |
| sm   | 8px   | Inline spacing    |
| md   | 16px  | Component spacing |
| lg   | 24px  | Section spacing   |
| xl   | 32px  | Page spacing      |
| 2xl  | 48px  | Major sections    |

### 1.4 Components Base

| Component | States                                    | Default         |
| --------- | ----------------------------------------- | --------------- |
| Button    | Default, Hover, Active, Disabled, Loading | Primary Style   |
| Input     | Default, Focus, Error, Disabled, Filled   | Empty           |
| Badge     | Active, Invited, Deactivated, Pending     | Gray            |
| Avatar    | User Initial or Placeholder               | Gray Background |

---

## 2. Page: Organization Application

**Route:** `/apply-organization` or `/onboarding/organization`

**Purpose:** 允許新使用者申請建立組織。此頁面收集組織名稱和可選描述，建立組織並自動建立第一位 admin 使用者。

### 2.1 Page Layout

```
┌─────────────────────────────────────────┐
│ Header                                  │
│ Logo | "Apply for Organization"         │
└─────────────────────────────────────────┘
│                                         │
│  ┌────────────────────────────────────┐ │
│  │ Organization Application Form      │ │
│  │                                    │ │
│  │ Organization Name *                │ │
│  │ ┌────────────────────────────────┐ │ │
│  │ │ [Input]                        │ │ │
│  │ └────────────────────────────────┘ │ │
│  │ (Placeholder: "Acme Corp")         │ │
│  │                                    │ │
│  │ Description (optional)             │ │
│  │ ┌────────────────────────────────┐ │ │
│  │ │ [Textarea]                     │ │ │
│  │ └────────────────────────────────┘ │ │
│  │ (Placeholder: "Our company...")    │ │
│  │                                    │ │
│  │ Admin Email *                      │ │
│  │ ┌────────────────────────────────┐ │ │
│  │ │ [Input - type="email"]         │ │ │
│  │ └────────────────────────────────┘ │ │
│  │ (This becomes the first admin)     │ │
│  │                                    │ │
│  │ Admin Password *                   │ │
│  │ ┌────────────────────────────────┐ │ │
│  │ │ [Input - type="password"]      │ │ │
│  │ └────────────────────────────────┘ │ │
│  │                                    │ │
│  │ ┌──────────────┐  ┌─────────────┐ │ │
│  │ │ Cancel       │  │ Apply       │ │ │
│  │ └──────────────┘  └─────────────┘ │ │
│  └────────────────────────────────────┘ │
│                                         │
└─────────────────────────────────────────┘
```

### 2.2 Form Fields

#### Field: Organization Name

- **Label:** "Organization Name"
- **Required:** Yes (marked with *)
- **Type:** Text Input
- **Placeholder:** "Acme Corp"
- **Validation:**
  - Min Length: 3 characters
  - Max Length: 100 characters
  - Required: Cannot be empty
  - Error Message: "Organization name must be 3-100 characters"
- **Help Text:** "This is your company or team name. You can change it later."
- **Character Counter:** "25/100" (optional, shown on focus)

#### Field: Description

- **Label:** "Description (optional)"
- **Required:** No
- **Type:** Textarea
- **Placeholder:** "e.g., Our company focuses on..."
- **Rows:** 4
- **Max Length:** 500 characters
- **Character Counter:** "0/500"
- **Help Text:** "Tell us about your organization."

#### Field: Admin Email

- **Label:** "Admin Email"
- **Required:** Yes (marked with *)
- **Type:** Email Input
- **Placeholder:** "your.email@company.com"
- **Validation:**
  - Format: Valid email format
  - Uniqueness: Must not exist in system (check global scope)
  - Error Message: "Please enter a valid email address"
  - Duplicate Error: "This email is already registered"
- **Help Text:** "The email for the organization admin (you). This cannot be changed after setup."

#### Field: Admin Password

- **Label:** "Admin Password"
- **Required:** Yes (marked with *)
- **Type:** Password Input
- **Placeholder:** "••••••••"
- **Validation:**
  - Min Length: 8 characters
  - Must contain: Uppercase, lowercase, number, special character
  - Error Message: "Password must be at least 8 characters with uppercase, lowercase, number, and special character"
- **Strength Indicator:** (optional)
  ```
  Strength: ▮▮▯ Moderate
  ```
- **Show/Hide Toggle:** Eye icon to toggle password visibility
- **Help Text:** "Create a strong password."

#### Field: Confirm Password

- **Label:** "Confirm Password"
- **Required:** Yes (marked with *)
- **Type:** Password Input
- **Validation:**
  - Must match "Admin Password"
  - Error Message: "Passwords do not match"

### 2.3 Buttons

#### Button: Apply

- **Type:** Primary Button
- **Label:** "Apply"
- **State:** Enabled (if all validations pass) | Disabled (if validations fail)
- **Loading State:** Shows spinner and "Applying..." text while processing
- **Action:** Submit form
  - Call POST `/api/v1/organizations` with form data
  - On success: Show success message and redirect to login or organization dashboard
  - On error: Display error message and allow retry

#### Button: Cancel

- **Type:** Secondary Button
- **Label:** "Cancel"
- **Action:** Navigate back or close dialog

### 2.4 Success State

On successful organization application:

```
┌─────────────────────────────────────────┐
│ ✓ Organization Created Successfully      │
│                                         │
│ Your organization "Acme Corp" has been  │
│ created. You are now the organization   │
│ admin.                                  │
│                                         │
│ ┌─────────────────────────────────────┐ │
│ │ [Go to Dashboard] [Login]           │ │
│ └─────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

---

## 3. Page: Member Management Dashboard

**Route:** `/organization/{org_id}/members` or `/members`

**Purpose:** Admin 管理組織成員。顯示所有成員（active、invited、deactivated），支援邀請新成員、重新寄送郵件、編輯、刪除、停用等操作。

### 3.1 Page Layout

```
┌────────────────────────────────────────────────────┐
│ Header                                             │
│ Logo | "Organization Settings" | User Menu         │
└────────────────────────────────────────────────────┘
│                                                    │
│ Tab: [Overview] [Members] [Products] [Settings]   │
│                                                    │
│ ┌──────────────────────────────────────────────┐  │
│ │ Members (4/4 Active)                         │  │
│ │ ┌────────────────────────────────────────┐   │  │
│ │ │ [Invite Member Button]                 │   │  │
│ │ └────────────────────────────────────────┘   │  │
│ │                                              │  │
│ │ ┌────────────────────────────────────────┐   │  │
│ │ │ Email      | Role  | Status  | Actions│   │  │
│ │ ├────────────────────────────────────────┤   │  │
│ │ │ admin@... | Admin | Active  | ━━━━━━━│   │  │
│ │ │ user1@... | Mem   | Active  | [⋮] ▼  │   │  │
│ │ │ user2@... | Mem   | Invited | [⋮] ▼  │   │  │
│ │ │ user3@... | Mem   | Deact.  | [⋮] ▼  │   │  │
│ │ └────────────────────────────────────────┘   │  │
│ │                                              │  │
│ └──────────────────────────────────────────────┘  │
│                                                    │
└────────────────────────────────────────────────────┘
```

### 3.2 Header Section

#### Title and Stats

- **H2 Title:** "Members"
- **Subtitle:** "Invite and manage team members"
- **Stats:** "3 active members (out of 3 allowed)" or similar quota message
- **Color Coding:**
  - If 3/3: Green with "Quota full" badge
  - If < 3/3: Blue with "n slots available"

#### Invite Member Button

- **Type:** Primary Button
- **Label:** "Invite Member" or "+ Add Member"
- **Action:** Opens modal or navigates to invite form

### 3.3 Member List

#### Table Structure

```
┌─────────────────┬───────────┬────────────┬──────────┐
│ Email           │ Role      │ Status     │ Actions  │
├─────────────────┼───────────┼────────────┼──────────┤
│ user@example.com│ Member    │ Active     │ ⋮ [▼]   │
└─────────────────┴───────────┴────────────┴──────────┘
```

#### Column: Email

- **Content:** User email address
- **Copyable:** On hover, show copy icon
- **Link:** Optionally clickable to view user details

#### Column: Role

- **Content:** "Admin" or "Member"
- **Badge Style:**
  - Admin: Gold/Yellow badge
  - Member: Gray badge

#### Column: Status

- **Content:** Status badge with color
- **Badge Styles:**
  - `Active`: Green badge "Active"
  - `Invited`: Yellow/Warning badge "Invited" (with clock icon)
  - `Deactivated`: Gray badge "Deactivated"

#### Column: Actions (Dropdown Menu)

**For Invited Users:**
```
┌──────────────────────┐
│ Resend Email         │
│ Edit Email           │
│ Delete               │
└──────────────────────┘
```

**For Active Users:**
```
┌──────────────────────┐
│ Deactivate           │
└──────────────────────┘
```

**For Deactivated Users:**
```
┌──────────────────────┐
│ (No actions)         │
└──────────────────────┘
```

### 3.4 Modal: Invite Member

Opened when user clicks "Invite Member" button.

```
┌─────────────────────────────────────────┐
│ Invite Member                       [×] │
│                                         │
│ Email *                                 │
│ ┌─────────────────────────────────────┐ │
│ │ [Input - type="email"]              │ │
│ └─────────────────────────────────────┘ │
│ (Placeholder: "team@example.com")       │
│ (Error if email exists or quota full)   │
│                                         │
│ ┌──────────────┐  ┌────────────────┐   │
│ │ Cancel       │  │ Send Invite    │   │
│ └──────────────┘  └────────────────┘   │
└─────────────────────────────────────────┘
```

**Validation:**
- Email required and valid format
- Email must not already exist (globally)
- Quota check: If 3 active members, show error "Member quota full"

### 3.5 Modal: Confirm Delete Invited User

When user clicks "Delete" on invited member.

```
┌─────────────────────────────────────────┐
│ Delete Invitation                   [×] │
│                                         │
│ Are you sure you want to delete this    │
│ invitation for user@example.com?        │
│                                         │
│ This action cannot be undone.           │
│                                         │
│ ┌──────────────┐  ┌────────────────┐   │
│ │ Cancel       │  │ Delete         │   │
│ └──────────────┘  └────────────────┘   │
└─────────────────────────────────────────┘
```

### 3.6 Modal: Edit Email (Invited User)

When user clicks "Edit Email" on invited member.

```
┌─────────────────────────────────────────┐
│ Edit Email                          [×] │
│                                         │
│ Current Email                           │
│ user@old.com (cannot change)            │
│                                         │
│ New Email *                             │
│ ┌─────────────────────────────────────┐ │
│ │ [Input - type="email"]              │ │
│ └─────────────────────────────────────┘ │
│ (Placeholder: "newemail@example.com")   │
│                                         │
│ ┌──────────────┐  ┌────────────────┐   │
│ │ Cancel       │  │ Save & Resend  │   │
│ └──────────────┘  └────────────────┘   │
└─────────────────────────────────────────┘
```

**Validation:**
- New email required and valid
- New email must not already exist
- On success: Send new registration email to new address, invalidate old URL

### 3.7 Modal: Confirm Deactivate Active User

When user clicks "Deactivate" on active member.

```
┌─────────────────────────────────────────┐
│ Deactivate Member                   [×] │
│                                         │
│ Are you sure you want to deactivate     │
│ user@example.com?                       │
│                                         │
│ This user will no longer be able to:    │
│ • Log in to the system                  │
│ • Access organization data              │
│                                         │
│ The account can be reactivated later.   │
│                                         │
│ ┌──────────────┐  ┌────────────────┐   │
│ │ Cancel       │  │ Deactivate     │   │
│ └──────────────┘  └────────────────┘   │
└─────────────────────────────────────────┘
```

### 3.8 Toast/Notification Messages

**Success Cases:**
```
✓ Member invitation sent to user@example.com
✓ Email updated. New registration link sent.
✓ Member deactivated successfully
✓ Invitation deleted
```

**Error Cases:**
```
✗ Email already registered
✗ Member quota full (3 active members)
✗ Failed to send invitation. Please try again.
```

---

## 4. Page: Product Creation

**Route:** `/organization/{org_id}/products/new` or `/products/create`

**Purpose:** Admin 建立組織內的產品。收集產品名稱和可選描述。

### 4.1 Page Layout

```
┌────────────────────────────────────────────────────┐
│ Header                                             │
│ Logo | "Products" | User Menu                      │
└────────────────────────────────────────────────────┘
│                                                    │
│ Tab: [Overview] [Members] [Products] [Settings]   │
│                                                    │
│ ┌──────────────────────────────────────────────┐  │
│ │ Create Product                               │  │
│ │                                              │  │
│ │ Product Name *                               │  │
│ │ ┌────────────────────────────────────────┐   │  │
│ │ │ [Input]                                │   │  │
│ │ └────────────────────────────────────────┘   │  │
│ │ (Placeholder: "Document AI")                 │  │
│ │                                              │  │
│ │ Description (optional)                       │  │
│ │ ┌────────────────────────────────────────┐   │  │
│ │ │ [Textarea]                             │   │  │
│ │ └────────────────────────────────────────┘   │  │
│ │ (Placeholder: "RAG-powered analysis...")    │  │
│ │                                              │  │
│ │ ┌──────────────┐  ┌─────────────────────┐   │  │
│ │ │ Cancel       │  │ Create Product      │   │  │
│ │ └──────────────┘  └─────────────────────┘   │  │
│ └──────────────────────────────────────────────┘  │
│                                                    │
└────────────────────────────────────────────────────┘
```

### 4.2 Form Fields

#### Field: Product Name

- **Label:** "Product Name"
- **Required:** Yes (marked with *)
- **Type:** Text Input
- **Placeholder:** "Document AI"
- **Validation:**
  - Min Length: 1 character
  - Max Length: 200 characters
  - Required: Cannot be empty
  - Error Message: "Product name is required (max 200 characters)"
- **Help Text:** "Give your product a clear, descriptive name."
- **Character Counter:** "15/200" (optional)

#### Field: Description

- **Label:** "Description (optional)"
- **Required:** No
- **Type:** Textarea
- **Placeholder:** "e.g., RAG-powered document analysis and retrieval..."
- **Rows:** 4
- **Max Length:** 1000 characters
- **Character Counter:** "0/1000"
- **Help Text:** "Describe what this product does."

### 4.3 Buttons

#### Button: Create Product

- **Type:** Primary Button
- **Label:** "Create Product"
- **State:** Enabled (if name is not empty) | Disabled (if name is empty)
- **Loading State:** Shows spinner and "Creating..." text
- **Action:** Submit form
  - Call POST `/api/v1/organizations/{org_id}/products`
  - On success: Show success message and redirect to product details or products list
  - On error: Display error message

#### Button: Cancel

- **Type:** Secondary Button
- **Label:** "Cancel"
- **Action:** Navigate back without saving

### 4.4 Success State

On successful product creation:

```
┌─────────────────────────────────────────┐
│ ✓ Product Created Successfully          │
│                                         │
│ Product "Document AI" has been created. │
│                                         │
│ ┌─────────────────────────────────────┐ │
│ │ [Go to Product] [View All Products] │ │
│ └─────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

---

## 5. Password Setup Page (From Email Link)

**Route:** `/auth/register?token={registration_token}`

**Purpose:** Invited 使用者透過 email 連結開啟此頁面設定密碼。

### 5.1 Page Layout

```
┌────────────────────────────────────┐
│ Header                             │
│ Logo                               │
└────────────────────────────────────┘
│                                    │
│  ┌──────────────────────────────┐  │
│  │ Complete Registration         │  │
│  │                              │  │
│  │ Email                        │  │
│  │ user@example.com (read-only) │  │
│  │                              │  │
│  │ Password *                   │  │
│  │ ┌────────────────────────────┐ │  │
│  │ │ [Input - type="password"] │ │  │
│  │ └────────────────────────────┘ │  │
│  │                              │  │
│  │ Confirm Password *           │  │
│  │ ┌────────────────────────────┐ │  │
│  │ │ [Input - type="password"] │ │  │
│  │ └────────────────────────────┘ │  │
│  │                              │  │
│  │ ┌─────────────────────────┐   │  │
│  │ │ Complete Registration   │   │  │
│  │ └─────────────────────────┘   │  │
│  └──────────────────────────────┘  │
│                                    │
└────────────────────────────────────┘
```

### 5.2 Form Fields

#### Field: Email (Read-Only Display)

- **Label:** "Email"
- **Display:** user@example.com (gray, read-only)
- **Help Text:** "The email associated with your account"

#### Field: Password

- **Label:** "Password"
- **Required:** Yes
- **Type:** Password Input with show/hide toggle
- **Validation:**
  - Min: 8 characters
  - Must contain uppercase, lowercase, number, special character
  - Error: "Password must meet requirements above"
- **Requirements Checklist:**
  - ☐ At least 8 characters
  - ☐ One uppercase letter
  - ☐ One lowercase letter
  - ☐ One number
  - ☐ One special character

#### Field: Confirm Password

- **Label:** "Confirm Password"
- **Required:** Yes
- **Type:** Password Input
- **Validation:**
  - Must match Password field
  - Error: "Passwords do not match"

### 5.3 Button

#### Button: Complete Registration

- **Type:** Primary Button
- **Label:** "Complete Registration"
- **State:** Enabled (if all validations pass) | Disabled otherwise
- **Loading State:** Shows spinner and "Setting up..." text
- **Action:** Submit form
  - Call POST `/api/v1/auth/register` with token and password
  - On success: Show success message, auto-redirect to login
  - On error: Display error (e.g., "Link expired")

---

## 6. Responsive Design Rules

### 6.1 Desktop (≥1024px)

- Full-width layouts with padding (48px on sides)
- Tables and lists displayed as standard grids
- Modals centered on screen (max-width: 600px)
- Two-column forms where applicable

### 6.2 Tablet (768px - 1023px)

- Reduced padding (24px on sides)
- Tables may stack if needed
- Modals take 90% width
- Single-column forms

### 6.3 Mobile (<768px)

- Full bleed (8px padding)
- All forms single column
- Modals full screen or bottom sheet
- Tables transform to card layout
- Navigation switches to mobile menu (hamburger icon)

---

## 7. Accessibility Requirements

- All form labels associated with inputs via `<label htmlFor=>`
- Error messages linked to inputs via `aria-describedby`
- Keyboard navigation support: Tab, Enter, Escape
- Color not the only indicator (use icons + text)
- Minimum touch target size: 44x44px
- ARIA live regions for async messages
- WCAG 2.1 Level AA compliance

---

## 8. Error States & Validations

### 8.1 Real-Time Validation

- Email format validation on blur
- Password strength check as user types
- Character counters live update
- Duplicate email check (debounced)

### 8.2 Form-Level Error

```
┌──────────────────────────────┐
│ ✗ Failed to create account.  │
│   Error: Invalid email       │
└──────────────────────────────┘
```

### 8.3 Field-Level Error

```
Email *
┌────────────────────────┐
│ [Input - red border]   │
└────────────────────────┘
✗ This email is already registered
```

---

## 9. State Transitions & Flows

### 9.1 Organization Creation Flow

```
Application Form
    ↓ (Submit)
Loading State
    ↓ (Success)
Success Message
    ↓ (Button Click)
Redirect to Dashboard
```

### 9.2 Member Invitation Flow

```
Member List
    ↓ (Click "Invite")
Invite Modal
    ↓ (Enter Email & Submit)
Loading
    ↓ (Success)
Invitation Sent Toast
    ↓ (New row appears with "Invited" status)
Updated Member List
```

### 9.3 Password Setup Flow (Email Link)

```
Email Link Clicked
    ↓
Setup Form Loaded
    ↓ (Enter Password & Submit)
Loading
    ↓ (Success)
Success Message
    ↓ (Auto redirect after 2s)
Login Page or Dashboard
```

---

## 10. Interactive States & Micro-Interactions

### 10.1 Button States

| State          | Appearance                  | Cursor      |
| -------------- | --------------------------- | ----------- |
| Default        | Solid color, normal text    | pointer     |
| Hover          | Darker shade, shadow        | pointer     |
| Active/Pressed | Even darker, pressed effect | pointer     |
| Disabled       | Grayed out, lighter text    | not-allowed |
| Loading        | Shows spinner, text changes | wait        |

### 10.2 Input States

| State         | Border        | Background   | Text                          |
| ------------- | ------------- | ------------ | ----------------------------- |
| Empty/Default | Gray          | White        | Placeholder text (light gray) |
| Focus         | Primary color | White        | Black                         |
| Filled        | Gray          | White        | Black                         |
| Error         | Red           | Light red bg | Black with error icon         |
| Disabled      | Gray          | Light gray   | Gray text                     |

### 10.3 Hover Effects

- Links: Underline appears
- Buttons: Background darkens, shadow adds
- List rows: Subtle background highlight
- Dropdowns: Show chevron animation

### 10.4 Animations

- Modal open: Fade in + slight scale from center (200ms)
- Toast notification: Slide in from top-right (300ms)
- Loading spinner: Continuous rotation (1s per rotation)
- Transitions: `transition: all 0.3s ease` as default

---

## 11. Data Display Components

### 11.1 Status Badge Component

```
Active: 
  <Badge variant="success" text="Active" icon="check-circle" />

Invited:
  <Badge variant="warning" text="Invited" icon="clock" />

Deactivated:
  <Badge variant="gray" text="Deactivated" icon="minus-circle" />
```

### 11.2 Quota Indicator

```
Members (3/3) [████████] 100%
Members (2/3) [████░░░░]  67%
```

---

## 12. Form Patterns

### 12.1 Multi-Step Forms (If Used Later)

```
Step 1: Organization Info
Step 2: Admin Details
Step 3: Confirm & Create
```

Progress indicator: `Step 1 of 3 ▸ ▹ ▹`

---

## 13. Implementation Notes for Claude Design

This document provides:
- ✅ Complete UI structure and layouts
- ✅ Component definitions with states
- ✅ Responsive breakpoints
- ✅ Accessibility requirements
- ✅ Color, typography, and spacing tokens
- ✅ Micro-interactions and animations
- ✅ Error states and validations
- ✅ Data display patterns

**Use this as the single source of truth for generating:**
1. Figma design files
2. React component specifications
3. HTML/CSS prototypes
4. Design system documentation

---

## 14. Version History

| Version | Date       | Author | Changes                       |
| ------- | ---------- | ------ | ----------------------------- |
| 1.0     | 2026-08-13 | AI     | Initial UI Design Requirement |
