# SaaS Organization Onboarding — Static HTML (v1.0)

Static reference pages for building the React + TypeScript SPA. Each file is a standalone screen/state; markup and classes come from the Nocturne design system (styles.css, included).

## Files
- apply_organization.html — org application form
- organization_created.html — success state after applying
- member_management.html — members dashboard (Members tab)
- invite_member_modal.html / delete_invitation_modal.html / edit_email_modal.html / deactivate_member_modal.html — modal states over the members page
- product_list.html — Products tab, list view
- product_creation.html — Products tab, create form
- product_created.html — success state after creating a product
- dashboard_overview.html — Overview tab
- organization_settings.html — Settings tab
- password_setup.html — registration page opened from the invite email link
- registration_complete.html — success state after setting a password

All pages share styles.css. No JS logic is wired up — forms/buttons are static markup for componentizing into React.
