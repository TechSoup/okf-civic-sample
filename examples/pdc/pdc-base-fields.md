# PDC Base Fields

This is a reference copy of the [Philanthropy Data Commons base fields list](https://philanthropydatacommons.org/base-fields-list/). PDC owns this list and changes it from time to time. If this copy and the live page disagree, the live page is correct.

- **Copied from:** https://philanthropydatacommons.org/base-fields-list/
- **Copied on:** 2026-12-16
- **Field count:** 296 fields in 11 categories

The crosswalk in [pdc-data-dictionary.md](pdc-data-dictionary.md) uses the **Short Code** column. Every short code it maps to must appear in this list.

## Categories

**API Value** is how PDC's API names each category (the `category` of a base field). The values come from PDC's source code ([BaseField.ts](https://github.com/PhilanthropyDataCommons/service/blob/main/src/types/BaseField.ts)); each is matched to a display name by its wording. Only `organization` has also been seen in real PDC data.

| Category | API Value | Fields |
|:---------|:----------|-------:|
| Organizational Data | organization | 118 |
| Project or Initiative Data | project | 97 |
| Needs Assessment Data | needs_assessment | 6 |
| Methodology & Approach Data | methodology | 17 |
| Budget Data | budget | 18 |
| Evaluation Data | evaluation | 19 |
| Sustainability Data | sustainability | 1 |
| Partnerships & Collaborations Data | partnerships | 1 |
| Impact & Outcomes Data | outcomes | 10 |
| Technical Data | technical | 6 |
| Uncategorized Data | uncategorized | 3 |

## Fields

Rows are grouped by category and sorted by label within each category. Text is copied exactly as PDC publishes it. Leave a cell empty if PDC gives no value.

| Category | Label | Short Code | Data Type | Sensitivity | Description |
|:---------|:------|:-----------|:----------|:------------|:------------|
| Organizational Data | Authorized Banking Contacts | authorized_banking_contacts | string | restricted | People authorized to act on the organization's bank accounts, such as confirming payment details for grants. |
| Organizational Data | EIN Foreign Entities | ein_foreign_entities | string | restricted | Tax or registration number for an organization based outside the United States that does not have a U.S. EIN. |
| Organizational Data | Fiscal Sponsor City | fiscal_sponsor_city | string | public | City where the fiscal sponsor is located. |
| Organizational Data | Fiscal Sponsor Country | fiscal_sponsor_country | string | public | Country where the fiscal sponsor is located. |
| Organizational Data | Fiscal Sponsor County | fiscal_sponsor_county | string | public | County where the fiscal sponsor is located. |
| Organizational Data | Fiscal Sponsor Organization Reference | fiscal_sponsor_organization_reference | string | public | Reference linking to the fiscal sponsor's own organization record. |
| Organizational Data | Fiscal Sponsor Postal Code | fiscal_sponsor_postal_code | string | public | Postal or ZIP code of the fiscal sponsor's address. |
| Organizational Data | Fiscal Sponsor State/Province | fiscal_sponsor_state_province | string | public | State or province where the fiscal sponsor is located. |
| Organizational Data | Fiscal Sponsor Street Address 1 | fiscal_sponsor_street_address_1 | string | public | First line of the fiscal sponsor's street address. |
| Organizational Data | Fiscal Sponsor Street Address 2 | fiscal_sponsor_street_address_2 | string | public | Second line of the fiscal sponsor's street address, such as a suite or unit number. |
| Organizational Data | Organization Acronym | organization_acronym | string | restricted | Commonly used acronym or abbreviation of the organization's name. |
| Organizational Data | Organization Articles of Incorporation Document | organization_articles_of_incorporation_document | string | restricted | Copy of the articles of incorporation filed with the state to legally form the organization. |
| Organizational Data | Organization Audit Auditor Name | organization_audit_auditor_name | string | restricted | Name of the independent auditor or firm that performed the organization's most recent financial audit. |
| Organizational Data | Organization Audit Important Notes | organization_audit_important_notes | string | restricted | Notable findings, qualified opinions, or management letter comments from the organization's most recent audit. |
| Organizational Data | Organization Audit Last Completed | organization_audit_last_completed | string | restricted | Date or fiscal year of the organization's most recently completed independent financial audit. |
| Organizational Data | Organization Banking Contact | organization_banking_contact | string | restricted | Staff member responsible for the organization's banking matters, such as receiving grant payments. |
| Organizational Data | Organization Board Chair | organization_board_chair | string | restricted | Name of the person who chairs the organization's board. |
| Organizational Data | Organization Board Chair Title | organization_board_chair_title | string | restricted | Title held by the board's presiding officer, such as Chair or President. |
| Organizational Data | Organization Board Members | organization_board_members_names | file | restricted | File listing the members of the organization's board, often with their roles and affiliations. |
| Organizational Data | Organization Board Members - Count | organization_board_members_count | string | restricted | Number of people currently serving on the organization's board. |
| Organizational Data | Organization Board Men | organization_board_men | string | restricted | Number of men serving on the organization's board. |
| Organizational Data | Organization Board Men - Total | organization_board_men_total | string | restricted | Total number of men serving on the organization's board. |
| Organizational Data | Organization Board Women | organization_board_women | string | restricted | Number of women serving on the organization's board. |
| Organizational Data | Organization Board Women - Total | organization_board_women_total | string | restricted | Total number of women serving on the organization's board. |
| Organizational Data | Organization Charitable Organization | organization_charitable_organization | string | restricted | Indicates whether the organization is a registered charitable organization. |
| Organizational Data | Organization Charter Document | organization_charter_document | file | restricted | Copy of the organization's charter or founding governance document. |
| Organizational Data | Organization Child Protection Policy Document | organization_child_protection_policy_document | string | restricted | Copy of the organization's child protection or safeguarding policy. |
| Organizational Data | Organization City | organization_city | string | restricted | City where the organization is located. |
| Organizational Data | Organization Conflict of Interest Policy Document | organization_conflict_of_interest_policy_document | file | restricted | Copy of the organization's written conflict of interest policy. |
| Organizational Data | Organization Country | organization_country | string | restricted | Country where the organization is located. |
| Organizational Data | Organization County | organization_county | string | restricted | County where the organization is located. |
| Organizational Data | Organization DBA Name | organization_dba_name | string | restricted | Name the organization operates under if it differs from its legal name ("doing business as"). |
| Organizational Data | Organization Deductibility Code | organization_deductibility_code | string | public | IRS code indicating whether, and to what extent, contributions to the organization are tax-deductible. |
| Organizational Data | Organization Deductibility Status | organization_deductibility_status | string | public | Indicates whether contributions to the organization are tax-deductible, based on its listing in IRS Publication 78. |
| Organizational Data | Organization Demographic Info Required | organization_demographic_info_required | string | restricted | Indicates whether the organization is asked to provide demographic information about its board, staff, or leadership. |
| Organizational Data | Organization Demographics Last Updated | organization_demographics_last_updated | string | restricted | Date the organization last updated its demographic information. |
| Organizational Data | Organization Designation Letter | organization_designation_letter | file | public | Document confirming the organization's tax-exempt designation, such as an IRS determination letter. |
| Organizational Data | Organization Email | organization_email | email | restricted | General email address for the organization. |
| Organizational Data | Organization Entity Type | organization_entity_type | string | restricted | Legal form of the organization, such as nonprofit corporation, trust, LLC, or government entity. |
| Organizational Data | Organization Executive/Administrator | organization_executive_administrator | string | restricted | Name of the organization's executive director, CEO, or chief administrator. |
| Organizational Data | Organization Executive/Administrator Email | organization_exec_admin_email | email | public | Email address of the organization's executive director, CEO, or chief administrator. |
| Organizational Data | Organization Executive/Administrator First Name | organization_exec_admin_first_name | string | public | First name of the organization's executive director, CEO, or chief administrator. |
| Organizational Data | Organization Executive/Administrator Last Name | organization_exec_admin_last_name | string | public | Last name of the organization's executive director, CEO, or chief administrator. |
| Organizational Data | Organization Executive/Administrator Prefix | organization_exec_admin_prefix | string | public | Honorific prefix of the organization's chief executive, such as Dr. or Ms. |
| Organizational Data | Organization Executive/Administrator Title | organization_executive_administrator_title | string | restricted | Job title of the organization's executive director, CEO, or chief administrator. |
| Organizational Data | Organization Exemption Type Code | organization_exemption_type_code | string | public | IRS exemption type at time of revocation. |
| Organizational Data | Organization Fax | organization_fax | phone_number | public | The organization's fax number. |
| Organizational Data | Organization Financial Officer | organization_financial_officer | string | restricted | Name of the organization's chief financial officer or senior finance staff member. |
| Organizational Data | Organization Financial Statements | organization_financial_statements | string | restricted | The organization's financial statements, such as its statement of financial position, statement of activities, and statement of cash flows. |
| Organizational Data | Organization Fiscal Year End Date | organization_fiscal_year_end_date | string | restricted | Date on which the organization's fiscal year ends, such as June 30. |
| Organizational Data | Organization Fiscal Year End Date - Month | organization_fiscal_year_end_date_month | string | restricted | Month in which the organization's fiscal year ends. |
| Organizational Data | Organization Fiscal Year End Date - Year | organization_fiscal_year_end_date_year | string | restricted | Year in which the organization's current or most recent fiscal year ends. |
| Organizational Data | Organization Fiscal Year Start/End | organization_fiscal_year | string | public | Start and end dates of the organization's fiscal year. |
| Organizational Data | Organization Form 990 | organization_form_990 | file | public | Copy of the organization's most recent IRS Form 990 annual information return. |
| Organizational Data | Organization Foundation Code | organization_foundation_code | string | public | IRS foundation code identifying whether the organization is a public charity, private foundation, or private operating foundation, and the Code section that applies (e.g., 509(a)(1), 509(a)(2)). |
| Organizational Data | Organization Geographic Area | organization_geographic_area | string | restricted | Geographic area the organization serves, such as a city, region, state, or country. |
| Organizational Data | Organization Governing Body Compensation | organization_governing_body_compensation | string | restricted | Indicates whether governing body members are paid for their service, and if so, how. |
| Organizational Data | Organization Governing Body Financial Oversight | organization_governing_body_financial_oversight | string | restricted | Description of how the governing body oversees the organization's finances, such as through a finance or audit committee. |
| Organizational Data | Organization Governing Body Number of Terms Permitted | organization_governing_body_number_of_terms_permitted | string | restricted | Maximum number of consecutive terms a governing body member may serve. |
| Organizational Data | Organization Governing Body Term Duration | organization_governing_body_term_duration | string | restricted | Length of a single governing body term, such as three years. |
| Organizational Data | Organization Governing Body Type | organization_governing_body_type | string | restricted | Type of body that governs the organization, such as a board of directors or board of trustees. |
| Organizational Data | Organization Grants Officer | organization_grants_officer | string | restricted | Name of the staff member who manages grants for the organization. |
| Organizational Data | Organization has Child Protection Policy | organization_has_child_protection_policy | string | restricted | Indicates whether the organization has a written child protection or safeguarding policy. |
| Organizational Data | Organization Has Conflict of Interest Policy | organization_has_conflict_of_interest_policy | string | restricted | Indicates whether the organization has a written conflict of interest policy. |
| Organizational Data | Organization has Human Subjects Research Policy | organization_has_human_subjects_research_policy | string | restricted |  |
| Organizational Data | Organization Human Subjects Research Policy Document | organization_human_subjects_research_policy_document | string | restricted | Indicates whether the organization has a written policy for research involving human subjects. |
| Organizational Data | Organization ID | organization_id | string | restricted | Identifier for the organization in the system that supplied the data. |
| Organizational Data | Organization Information Change | organization_information_change | string | restricted | Description of significant changes to the organization's information since its last submission, such as new leadership, address, or legal status. |
| Organizational Data | Organization IRS Address | organization_irs_address | string | restricted | The organization's street address as recorded by the IRS. |
| Organizational Data | Organization IRS City | organization_irs_city | string | restricted | City of the organization's address as recorded by the IRS. |
| Organizational Data | Organization IRS Classification | organization_irs_classification | string | restricted | IRS classification code describing the type of exempt organization, as listed in the IRS Business Master File. |
| Organizational Data | Organization IRS Foundation Information | organization_irs_foundation_information | string | restricted | IRS foundation status details for the organization, such as whether it is a public charity or private foundation. |
| Organizational Data | Organization IRS Name | organization_irs_name | string | restricted | The organization's name as recorded by the IRS. |
| Organizational Data | Organization IRS Ruling Date | organization_irs_ruling_date | date | public | Date IRS granted tax-exempt status. |
| Organizational Data | Organization IRS State | organization_irs_state | string | restricted | State of the organization's address as recorded by the IRS. |
| Organizational Data | Organization IRS Subsection | organization_irs_subsection | string | restricted | Subsection of IRS Code section 501(c) under which the organization is exempt, such as 501(c)(3) or 501(c)(4). |
| Organizational Data | Organization IRS Tax Letter Document | organization_irs_tax_letter_document | file | restricted | Copy of the IRS letter confirming the organization's tax-exempt status. |
| Organizational Data | Organization IRS Zip | organization_irs_zip | string | restricted | ZIP code of the organization's address as recorded by the IRS. |
| Organizational Data | Organization Latitude EPSG:4326 | organization_latitude_epsg_4326 | string | restricted | Latitude of the organization's location in decimal degrees using the WGS 84 coordinate system (EPSG:4326). |
| Organizational Data | Organization Leadership | organization_leadership | string | restricted | Description of the organization's key leaders and their roles. |
| Organizational Data | Organization Legal Documents | organization_legal_documents | file | restricted | Legal documents for the organization, such as articles of incorporation, bylaws, or registration certificates. |
| Organizational Data | Organization Legal Name | organization_legal_name | string | restricted | The organization's full legal name as registered with the state or relevant government authority. |
| Organizational Data | Organization Lobbying Activities | organization_lobbying_activities | string | restricted | Description of any lobbying the organization conducts, including efforts to influence legislation. |
| Organizational Data | Organization Location | organization_location | string | restricted | General location of the organization, such as its city and state or full address. |
| Organizational Data | Organization Logo | organization_logo | file | public | Image file of the organization's logo. |
| Organizational Data | Organization Longitude EPSG:4326 | organization_longitude_epsg_4326 | string | restricted | Longitude of the organization's location in decimal degrees using the WGS 84 coordinate system (EPSG:4326). |
| Organizational Data | Organization Mission Statement | organization_mission_statement | string | restricted | The organization's mission statement describing its purpose and who it serves. |
| Organizational Data | Organization Name | organization_name | string | restricted | The name the organization is commonly known by. |
| Organizational Data | Organization Neighborhood | organization_neighborhood | string | restricted | Neighborhood where the organization is located. |
| Organizational Data | Organization NTEE Code | organization_ntee_code | string | public | The National Taxonomy of Exempt Entities is the standard nonprofit classification system. |
| Organizational Data | Organization Operating Budget | organization_operating_budget | string | restricted | The organization's total annual operating budget for the current fiscal year. |
| Organizational Data | Organization Overview | organization_overview | string | restricted | Narrative overview of the organization, including its history, programs, and the communities it serves. |
| Organizational Data | Organization Paid Staff | organization_paid_staff | string | restricted | Number of paid staff the organization employs. |
| Organizational Data | Organization Phone | organization_phone | string | restricted | The organization's main phone number. |
| Organizational Data | Organization Postal Code | organization_postal_code | string | restricted | Postal or ZIP code of the organization's address. |
| Organizational Data | Organization Region | organization_region | string | restricted | Region where the organization is located, such as a multi-state or sub-national area. |
| Organizational Data | Organization Reinstatement Date | organization_reinstatement_date | date | public | Date exemption was reinstated after revocation. |
| Organizational Data | Organization Revocation Date | organization_revocation_date | date | public | Date IRS revoked tax-exempt status. |
| Organizational Data | Organization Revocation Posting Date | organization_revocation_posting_date | date | public | Date revocation was posted publicly by IRS. |
| Organizational Data | Organization Revocation Status | organization_revocation_status | string | public | Indicates whether the IRS has revoked the organization's tax-exempt status. |
| Organizational Data | Organization Ruling Date | organization_ruling_date | string | restricted | Date of the IRS ruling or determination letter that granted the organization's tax-exempt status. |
| Organizational Data | Organization Senior Staff Men - Total | organization_senior_staff_men_total | string | restricted | Number of men on the organization's senior staff. |
| Organizational Data | Organization Senior Staff Women - Total | organization_senior_staff_women_total | string | restricted | Number of women on the organization's senior staff. |
| Organizational Data | Organization Signatory | organization_signatory | string | restricted | Name of the person authorized to sign legal agreements on the organization's behalf. |
| Organizational Data | Organization Start Date | organization_start_date | string | restricted | Date the organization was founded or began operating. |
| Organizational Data | Organization State/Province | organization_state_province | string | restricted | State or province where the organization is located. |
| Organizational Data | Organization Status | organization_status | string | public | Current operating or legal status of the organization, such as active, inactive, or dissolved. |
| Organizational Data | Organization Street Address 1 | organization_street_address_1 | string | restricted | First line of the organization's street address. |
| Organizational Data | Organization Street Address 2 | organization_street_address_2 | string | restricted | Second line of the organization's street address, such as a suite or unit number. |
| Organizational Data | Organization Tax ID | organization_tax_id | string | restricted | The organization's tax identification number, such as a U.S. Employer Identification Number (EIN). |
| Organizational Data | Organization Tax Period | organization_tax_period | string | restricted | Tax period (year and month) of the organization's most recent return on file with the IRS. |
| Organizational Data | Organization Tax Status Date | organization_tax_status_date | string | restricted | Date the organization's current tax-exempt status took effect. |
| Organizational Data | Organization Unit | organization_unit | string | restricted | Department, division, or program unit within the organization responsible for the work. |
| Organizational Data | Organization Volunteers | organization_volunteers | number | public | Number of volunteers who supported the organization during the reporting period. |
| Organizational Data | Organization Website | organization_website | string | restricted | URL of the organization's website. |
| Organizational Data | Organization Whistleblower Policy | organization_whistleblower_policy | string | restricted | Indicates whether the organization has a written whistleblower policy. |
| Organizational Data | Organization Whistleblower Policy Document | organization_whistleblower_policy_document | file | restricted | Copy of the organization's written whistleblower policy. |
| Organizational Data | Organization Workplace Issues | organization_workplace_issues | string | restricted | Disclosure of significant workplace issues, such as pending legal claims, investigations, or labor disputes. |
| Project or Initiative Data | Additional Information From Applicant | additional_information_from_applicant | string | restricted | Any other information the applicant wants to share that is not captured elsewhere. |
| Project or Initiative Data | Community Definition/Overview | community_definition_overview | string | public | Description of the community the project will serve and how the applicant defines it. |
| Project or Initiative Data | Initiative Attachment 1 | initiative_attachment1 | file | restricted | File attachment related to the initiative |
| Project or Initiative Data | Initiative Attachment 2 | initiative_attachment2 | file | restricted | File attachment related to the initiative 2 |
| Project or Initiative Data | Initiative Description | initiative_description | string | restricted | Description of the initiative |
| Project or Initiative Data | Initiative End Date | initiative_end_date | string | restricted | End date of the initiative |
| Project or Initiative Data | Initiative Focus Area | initiative_focus_area | string | restricted | Focus area of the initiative |
| Project or Initiative Data | Initiative Link 1 | initiative_link1 | url | restricted | URL link to a location about the initiative |
| Project or Initiative Data | Initiative Link 2 | initiative_link2 | url | restricted | URL link to a location about the initiative 2 |
| Project or Initiative Data | Initiative Start Date | initiative_start_date | string | restricted | Start date of the initiative |
| Project or Initiative Data | Initiative Status | initiative_status | string | restricted | Status of the initiative |
| Project or Initiative Data | Initiative Summary | initiative_summary | string | restricted | Summary of the initiative |
| Project or Initiative Data | Proposal Abstract | proposal_abstract | string | restricted | Short summary of the proposed project, typically one paragraph, covering its goals, approach, and expected results. |
| Project or Initiative Data | Proposal Activities | proposal_activities | string | restricted | Description of the specific activities the project will carry out. |
| Project or Initiative Data | Proposal Additional Contact Name | proposal_additional_contact_name | string | restricted | Name of an additional contact for the proposal besides the primary contact. |
| Project or Initiative Data | Proposal Age Group | proposal_age_group | string | restricted | Age groups the project will serve. |
| Project or Initiative Data | Proposal Agreement with Fiscal Agent Document | proposal_agreement_with_fiscal_agent_document | file | restricted | Copy of the agreement between the applicant and its fiscal agent or sponsor. |
| Project or Initiative Data | Proposal All Counties Served By Project | proposal_all_counties_served_by_project | string | public | All counties the proposed project will serve. |
| Project or Initiative Data | Proposal Challenges and Risks | proposal_challenges_and_risks | string | restricted | Anticipated challenges and risks to the project and how the applicant plans to address them. |
| Project or Initiative Data | Proposal Context | proposal_context | string | restricted | Background on the issue, setting, or circumstances that frame the proposed project. |
| Project or Initiative Data | Proposal Date | proposal_date | string | restricted | Date the proposal was submitted. |
| Project or Initiative Data | Proposal Demographics | proposal_demographics | string | restricted | Demographic characteristics of the people the project will serve. |
| Project or Initiative Data | Proposal Duration | proposal_duration | string | restricted | Length of the proposed project or grant period, such as 12 months. |
| Project or Initiative Data | Proposal End Date | proposal_end_date | string | restricted | Date the proposed project or grant period is expected to end. |
| Project or Initiative Data | Proposal Ethnicity | proposal_ethnicity | string | restricted | Ethnic makeup of the people the project will serve. |
| Project or Initiative Data | Proposal Fiscal Sponsor Contact Email | proposal_fiscal_sponsor_contact_email | string | restricted | Email address of the main contact at the fiscal sponsor. |
| Project or Initiative Data | Proposal Fiscal Sponsor Contact First Name | proposal_fiscal_sponsor_contact_first_name | string | restricted | First name of the main contact at the fiscal sponsor. |
| Project or Initiative Data | Proposal Fiscal Sponsor Contact Last Name | proposal_fiscal_sponsor_contact_last_name | string | restricted | Last name of the main contact at the fiscal sponsor. |
| Project or Initiative Data | Proposal Fiscal Sponsor EIN | proposal_fiscal_sponsor_ein | string | restricted | Employer Identification Number (EIN) of the applicant's fiscal sponsor. |
| Project or Initiative Data | Proposal Fiscal Sponsor Information | proposal_fiscal_sponsor_information | string | restricted | General information about the fiscal sponsor and its relationship to the applicant. |
| Project or Initiative Data | Proposal Fiscal Sponsor Location | proposal_fiscal_sponsor_location | string | restricted | Location of the fiscal sponsor, such as its city and state. |
| Project or Initiative Data | Proposal Fiscal Sponsor Name | proposal_fiscal_sponsor_name | string | restricted | Legal name of the applicant's fiscal sponsor. |
| Project or Initiative Data | Proposal Fiscal Sponsor Signatory | proposal_fiscal_sponsor_signatory | string | restricted | Name of the person authorized to sign agreements on the fiscal sponsor's behalf. |
| Project or Initiative Data | Proposal Fiscal Sponsor? | proposal_fiscal_sponsor | string | restricted | Indicates whether the applicant is applying through a fiscal sponsor. |
| Project or Initiative Data | Proposal Focus | proposal_focus | string | restricted | Primary issue area or focus of the proposed project. |
| Project or Initiative Data | Proposal Funding Category | proposal_funding_category | string | restricted | Funding category under which the proposal is submitted. |
| Project or Initiative Data | Proposal Funding Summary | proposal_funding_summary | string | restricted | Summary of the project's funding, including the amount requested and other sources of support. |
| Project or Initiative Data | Proposal Funds Fiscal Agent Duties Research or Conference | proposal_funds_fiscal_agent_duties_research_or_conference | string | restricted | Indicates whether grant funds will pay for fiscal agent duties, research, or conferences. |
| Project or Initiative Data | Proposal Funds Fiscal Agent Duties Research or Conference Explanation | proposal_funds_fiscal_agent_duties_research_or_conference_explanation | string | restricted | Explanation of how grant funds will cover fiscal agent duties, research, or conference costs. |
| Project or Initiative Data | Proposal Funds Locations Under US Sanction | proposal_funds_locations_under_us_sanction | string | restricted | Indicates whether grant funds will be used in countries or regions subject to U.S. sanctions. |
| Project or Initiative Data | Proposal Funds Locations Under US Sanction Explanation | proposal_funds_locations_under_us_sanction_explanation | string | restricted | Explanation of any project activities or funds directed to countries or regions subject to U.S. sanctions. |
| Project or Initiative Data | Proposal Funds Support Scholarships or Awards | proposal_funds_support_scholarships_or_awards | string | restricted | Indicates whether grant funds will support scholarships, fellowships, or other awards to individuals. |
| Project or Initiative Data | Proposal Funds Support Scholarships or Awards Explanation | proposal_funds_support_scholarships_or_awards_explanation | string | restricted | Explanation of how grant funds will support awards to individuals, including how recipients are selected. |
| Project or Initiative Data | Proposal Funds Support Unsupervised Entities | proposal_funds_support_unsupervised_entities | string | restricted | Indicates whether grant funds will pass to other entities the applicant does not directly oversee. |
| Project or Initiative Data | Proposal Heard About Opportunity From | proposal_heard_about_opportunity_from | string | restricted | How the applicant learned about this funding opportunity. |
| Project or Initiative Data | Proposal Leadership | proposal_leadership | string | restricted | Description of the people leading the proposed project and their relevant qualifications. |
| Project or Initiative Data | Proposal Location of Work | proposal_location_of_work | string | restricted | Primary location where the proposed work will take place. |
| Project or Initiative Data | Proposal Location of Work 2 | proposal_location_of_work_2 | string | restricted | An additional location where the proposed work will take place. |
| Project or Initiative Data | Proposal Name | proposal_name | string | restricted | Name used to identify the proposal. |
| Project or Initiative Data | Proposal Primary Contact County | proposal_primary_contact_county | string | restricted | County where the proposal's primary contact is located. |
| Project or Initiative Data | Proposal Primary Contact Degree | proposal_primary_contact_degree | string | restricted | Highest academic degree or professional credential of the proposal's primary contact. |
| Project or Initiative Data | Proposal Primary Contact Email | proposal_primary_contact_email | email | restricted | Email address of the proposal's primary contact. |
| Project or Initiative Data | Proposal Primary Contact First Name | proposal_primary_contact_first_name | string | public | First name of the proposal's primary contact. |
| Project or Initiative Data | Proposal Primary Contact Last Name | proposal_primary_contact_last_name | string | public | Last name of the proposal's primary contact. |
| Project or Initiative Data | Proposal Primary Contact Name | proposal_primary_contact_name | string | restricted | Full name of the primary contact for the proposal. |
| Project or Initiative Data | Proposal Primary Contact Organization | proposal_primary_contact_organization_name | string | restricted | Organization the proposal's primary contact is affiliated with. |
| Project or Initiative Data | Proposal Primary Contact Phone | proposal_primary_contact_phone | string | restricted | Phone number of the proposal's primary contact. |
| Project or Initiative Data | Proposal Primary Contact Phone Extension | proposal_primary_contact_phone_ext | string | public | Phone extension of the primary contact leading the proposed work. |
| Project or Initiative Data | Proposal Primary Contact Phone Mobile | proposal_primary_contact_phone_mobile | string | public | Mobile phone number of the proposal's primary contact. |
| Project or Initiative Data | Proposal Primary Contact Prefix | proposal_primary_contact_prefix | string | public | Honorific prefix of the proposal's primary contact, such as Dr. or Ms. |
| Project or Initiative Data | Proposal Primary Contact Title | proposal_primary_contact_title | string | restricted | Job title of the proposal's primary contact. |
| Project or Initiative Data | Proposal Program Area | proposal_program_area | string | public | The funder's program area that the proposal might fall under. |
| Project or Initiative Data | Proposal Project Director Email | proposal_project_director_email | email | public | Email address of the project director leading the proposed work. |
| Project or Initiative Data | Proposal Project Director First Name | proposal_project_director_first_name | string | public | First name of the project director leading the proposed work. |
| Project or Initiative Data | Proposal Project Director Last Name | proposal_project_director_last_name | string | public | Last name of the project director leading the proposed work. |
| Project or Initiative Data | Proposal Project Director Phone | proposal_project_director_phone | string | public | Phone number of the project director leading the proposed work. |
| Project or Initiative Data | Proposal Project Director Phone Extension | proposal_project_director_phone_ext | string | public | Phone extension of the project director leading the proposed work. |
| Project or Initiative Data | Proposal Project Director Phone Mobile | proposal_project_director_phone_mobile | string | public | Mobile phone number of the project director leading the proposed work. |
| Project or Initiative Data | Proposal Project Director Prefix | proposal_project_director_prefix | string | public | Honorific prefix of the project director, such as Dr. or Ms. |
| Project or Initiative Data | Proposal Project Director Title | proposal_project_director_title | string | public | Job title of the project director leading the proposed work. |
| Project or Initiative Data | Proposal Project Title | proposal_project_title | string | restricted | Title of the proposed project. |
| Project or Initiative Data | Proposal Purpose Statement | proposal_purpose_statement | string | restricted | Brief statement of what the requested grant will be used for and what it will accomplish. |
| Project or Initiative Data | Proposal Related Programs | proposal_related_programs | string | restricted | Other programs of the organization that connect to the proposed project. |
| Project or Initiative Data | Proposal Start Date | proposal_start_date | string | restricted | Date the proposed project or grant period is expected to begin. |
| Project or Initiative Data | Proposal Subgrantee List | proposal_subgrantee_list | string | restricted | List of organizations that will receive subgrants through the proposed project. |
| Project or Initiative Data | Proposal Submitter City/Town | proposal_submitter_city_town | string | restricted | City or town of the submitter's address. |
| Project or Initiative Data | Proposal Submitter Email | proposal_submitter_email | email | restricted | Email address of the person who submitted the proposal. |
| Project or Initiative Data | Proposal Submitter Extension | proposal_submitter_extension | string | restricted | Phone extension of the person who submitted the proposal. |
| Project or Initiative Data | Proposal Submitter First Name | proposal_submitter_first_name | string | restricted | First name of the person who submitted the proposal. |
| Project or Initiative Data | Proposal Submitter Last Name | proposal_submitter_last_name | string | restricted | Last name of the person who submitted the proposal. |
| Project or Initiative Data | Proposal Submitter Middle Initial | proposal_submitter_middle_initial | string | restricted | Middle initial of the person who submitted the proposal. |
| Project or Initiative Data | Proposal Submitter Mobile Phone | proposal_submitter_mobile_phone | string | restricted | Mobile phone number of the person who submitted the proposal. |
| Project or Initiative Data | Proposal Submitter Name | proposal_submitter_name | string | restricted | Full name of the person who submitted the proposal. |
| Project or Initiative Data | Proposal Submitter Phone | proposal_submitter_phone | string | restricted | Phone number of the person who submitted the proposal. |
| Project or Initiative Data | Proposal Submitter Prefix | proposal_submitter_prefix | string | restricted | Honorific prefix of the person who submitted the proposal, such as Dr. or Ms. |
| Project or Initiative Data | Proposal Submitter Region | proposal_submitter_region | string | restricted | Region where the person who submitted the proposal is located. |
| Project or Initiative Data | Proposal Submitter State Code | proposal_submitter_state_code | string | restricted | Two-letter state or province code of the submitter's address. |
| Project or Initiative Data | Proposal Submitter State/Province | proposal_submitter_state_province | string | restricted | State or province of the submitter's address. |
| Project or Initiative Data | Proposal Submitter Street Address 1 | proposal_submitter_street_address_1 | string | restricted | First line of the submitter's street address. |
| Project or Initiative Data | Proposal Submitter Street Address 2 | proposal_submitter_street_address_2 | string | restricted | Second line of the submitter's street address, such as a suite or unit number. |
| Project or Initiative Data | Proposal Submitter Suffix | proposal_submitter_suffix | string | restricted | Name suffix of the person who submitted the proposal, such as Jr. or III. |
| Project or Initiative Data | Proposal Submitter Title | proposal_submitter_title | string | restricted | Job title of the person who submitted the proposal. |
| Project or Initiative Data | Proposal Submitter Zip Code | proposal_submitter_zip_code | string | restricted | ZIP or postal code of the submitter's address. |
| Project or Initiative Data | Proposal Summary | proposal_summary | string | restricted | Summary of the proposed project, including its goals, activities, and expected results. |
| Project or Initiative Data | Proposal Supplemental Information | proposal_supplemental_information | string | restricted | Additional information or materials submitted with the proposal beyond the main narrative. |
| Project or Initiative Data | Proposal Type | proposal_type | string | restricted | Type of request, such as new, renewal, project support, or general operating support. |
| Project or Initiative Data | Review Additional Comments | review_additional_comments | string | restricted | Additional reviewer comments about the proposal not captured in other review fields. |
| Needs Assessment Data | Organization Policy Regarding Data Gathering from Children Document | organization_policy_regarding_data_gathering_from_children_document | file | restricted | Copy of the organization's policy on collecting data from children. |
| Needs Assessment Data | Proposal IRB Approval Needed | proposal_irb_approval_needed | string | restricted | Indicates whether the project needs Institutional Review Board (IRB) approval because it involves research with human subjects. |
| Needs Assessment Data | Proposal IRB Approval Obtained | proposal_irb_approval_obtained | string | restricted | Indicates whether the project has received Institutional Review Board (IRB) approval for research with human subjects. |
| Needs Assessment Data | Proposal Need | proposal_need | string | restricted | Description of the problem or need the project addresses and the evidence that it exists. |
| Needs Assessment Data | Proposal Research Involves Minors | proposal_research_involves_minors | string | restricted | Indicates whether research conducted through the project involves participants under 18. |
| Needs Assessment Data | Proposal Research Will be Published | proposal_research_will_be_published | string | restricted | Indicates whether research conducted through the project is expected to be published. |
| Methodology & Approach Data | Proposal Collects New Data from Individuals | proposal_collects_new_data_from_individuals | string | restricted | Indicates whether the project will collect new data directly from people, such as through surveys, interviews, or focus groups. |
| Methodology & Approach Data | Proposal Collects New or Personal Data Explanation | proposal_collects_new_or_personal_data_explanation | string | restricted |  |
| Methodology & Approach Data | Proposal Collects Personal Data | proposal_collects_personal_data | string | restricted | Explanation of what new or personal data the project will collect and how it will be stored and protected. |
| Methodology & Approach Data | Proposal Definitions Meal | proposal_definitions_meal | string | restricted | How the applicant defines a meal when counting meals provided. |
| Methodology & Approach Data | Proposal Engagement | proposal_engagement | string | restricted | Description of how the project will involve the community, partners, or people affected by the work. |
| Methodology & Approach Data | Proposal Equity | proposal_equity | string | restricted | Description of how the project considers and advances equity, including who benefits and who shares in decisions. |
| Methodology & Approach Data | Proposal Equivalency Determination | proposal_equivalency_determination | string | restricted | Indicates whether a non-U.S. grantee has, or will obtain, an equivalency determination showing it is comparable to a U.S. public charity. |
| Methodology & Approach Data | Proposal Involves Desk Research | proposal_involves_desk_research | string | restricted | Indicates whether the project involves desk research, meaning analysis of existing sources rather than collecting new data. |
| Methodology & Approach Data | Proposal Legislation | proposal_legislation | string | restricted | Description of any legislation the project relates to, depends on, or seeks to influence. |
| Methodology & Approach Data | Proposal Lobbying more than Grant | proposal_lobbying_more_than_grant | string | restricted | Indicates whether the project's planned lobbying expenses exceed the amount of the grant requested. |
| Methodology & Approach Data | Proposal Organizational Strengths | proposal_organizational_strengths | string | restricted | Description of the organization's strengths and capacity to carry out the project. |
| Methodology & Approach Data | Proposal Regrant | proposal_regrant | string | restricted | Indicates whether the applicant will regrant any portion of the funds to other organizations. |
| Methodology & Approach Data | Proposal Regrant Subgrantees | proposal_regrant_subgrantees | string | restricted | Organizations that will receive subgrants from the project's funds. |
| Methodology & Approach Data | Proposal Strategy | proposal_strategy | string | restricted | The overall approach the project will take to reach its goals. |
| Methodology & Approach Data | Proposal Supports Research | proposal_supports_research | string | restricted | Indicates whether grant funds will support research. |
| Methodology & Approach Data | Proposal Tactics and Methods | proposal_tactics_and_methods | string | restricted | The specific tactics and methods the project will use to carry out its strategy. |
| Methodology & Approach Data | Steps to Prevent Illegal Activity | steps_to_prevent_illegal_activity | string | restricted | Steps the applicant will take to ensure grant funds are not used for illegal activity. |
| Budget Data | Organization Grants Paid | organization_grants_paid | currency | public | Total amount of grants the organization paid to other organizations or individuals during the fiscal year. |
| Budget Data | Organization Latest Unaudited Financial Statement Document | organization_latest_unaudited_financial_statement_document | file | restricted | Copy of the organization's most recent unaudited financial statements. |
| Budget Data | Organization Net Assets | organization_net_assets | currency | public | The organization's total assets minus its total liabilities at the end of the fiscal year. |
| Budget Data | Organization Net Income | organization_net_income | currency | public | The organization's annual net income, calculated as total revenue minus total expenses for the fiscal year. |
| Budget Data | Organization Total Assets | organization_total_assets | currency | public | Total value of everything the organization owns, such as cash, investments, property, and receivables, at the end of the fiscal year. |
| Budget Data | Organization Total Expenses | organization_total_expenses | currency | public | Total expenses the organization incurred during the fiscal year across program, management, and fundraising activities. |
| Budget Data | Organization Total Liabilities | organization_total_liabilities | currency | public | Total amount the organization owes to others, such as loans, payables, and deferred revenue, at the end of the fiscal year. |
| Budget Data | Organization Total Revenue | organization_total_revenue | currency | public | Total revenue the organization received during the fiscal year from all sources, such as contributions, grants, program fees, and investments. |
| Budget Data | Proposal Amount Requested | proposal_amount_requested | string | restricted | Amount of funding the applicant is requesting from the funder. |
| Budget Data | Proposal Budget | proposal_budget | string | restricted | Budget for the proposal showing the project's projected expenses and revenue. |
| Budget Data | Proposal Budget Attachment | proposal_budget_attachment | file | restricted | Project budget file attached to the proposal. |
| Budget Data | Proposal Budget Narrative | proposal_budget_narrative | string | restricted | Written explanation of the project budget that describes each major cost and how it was calculated. |
| Budget Data | Proposal Expenditure Responsibility | proposal_expenditure_responsibility | string | restricted | Indicates whether the grant requires expenditure responsibility, the IRS oversight process a private foundation must follow when granting to an organization that is not a public charity. |
| Budget Data | Proposal Financial Attachment | proposal_financial_attachment | file | restricted | Financial documents attached to the proposal, such as financial statements or supporting budget detail. |
| Budget Data | Proposal Payments to Non-Employees | proposal_payments_to_non_employees | string | restricted | Indicates whether grant funds will be paid to people who are not employees of the organization, such as consultants, contractors, or stipend recipients. |
| Budget Data | Proposal Payments to Non-Employees Explanation | proposal_payments_to_non_employees_explanation | string | restricted | Explanation of who will receive grant-funded payments as non-employees, for what work, and in what amounts. |
| Budget Data | Proposal Project Budget | proposal_project_budget | string | restricted | Total budget for the proposed project across all funding sources. |
| Budget Data | Proposal Tipping Amount | proposal_tipping_amount | string | restricted | Optional amount the applicant or donor adds on top of the grant to support the platform or intermediary processing it. |
| Evaluation Data | CEO Review Method | ceo_review_method | string | restricted | Method by which the funder's CEO reviews or approves the proposal. |
| Evaluation Data | Proposal Additional Evaluation | proposal_additional_evaluation | string | public | Use to provide any additional summary evaluation information around the proposal |
| Evaluation Data | Proposal Learning and Evaluation | proposal_learning_and_evalution | string | restricted | Description of how the project will measure progress, evaluate results, and apply what it learns. |
| Evaluation Data | Review Amount Recommended | review_amount_recommended | string | restricted | Grant amount the reviewers recommend awarding. |
| Evaluation Data | Review Assigned To | review_assigned_to | string | restricted | Reviewer or staff member assigned to review the proposal. |
| Evaluation Data | Review Average Score | review_average_score | string | restricted | Average score the proposal received across all reviewers. |
| Evaluation Data | Review Close Date | review_close_date | string | restricted | Date the proposal's review record was closed. |
| Evaluation Data | Review Comments to Applicant | review_comments_to_applicant | string | restricted | Reviewer comments intended to be shared with the applicant. |
| Evaluation Data | Review Current Review Stage | review_current_review_stage | string | restricted | Stage the proposal is currently in within the funder's review workflow. |
| Evaluation Data | Review Date | review_date | string | restricted | Date the review was conducted. |
| Evaluation Data | Review End Date | review_end_date | string | restricted | Date the review of the proposal was completed. |
| Evaluation Data | Review Gallery Votes | review_gallery_votes | string | restricted | Number of votes the proposal received in a public or reviewer gallery. |
| Evaluation Data | Review Grant Agreement Date | review_grant_agreement_date | string | restricted | Date the grant agreement was issued or signed following an approved review. |
| Evaluation Data | Review Labels | review_labels | string | restricted | Tags or labels applied to the proposal during review for sorting and tracking. |
| Evaluation Data | Review Start Date | review_start_date | string | restricted | Date the review of the proposal began. |
| Evaluation Data | Review Status | review_status | string | restricted | Current status of the proposal in the review process, such as pending, approved, or declined. |
| Evaluation Data | Review Submission URL | review_submission_url | string | restricted | Link to the proposal in the review or grants management system. |
| Evaluation Data | Review Total Score | review_total_score | string | restricted | Total score the proposal received from reviewers. |
| Evaluation Data | Review Total Votes | review_total_votes | string | restricted | Total number of votes the proposal received from reviewers. |
| Sustainability Data | Proposal Sustainability | proposal_sustainability | string | restricted | Description of how the project or its results will continue after the grant period ends. |
| Partnerships & Collaborations Data | Significant Other Funders | significant_other_funders | string | restricted | Other major funders that currently or recently supported the organization or project. |
| Impact & Outcomes Data | Community Served Adolescents (14-18) | community_served_adolescents_14-18 | string | restricted | Number of adolescents (ages 14–18) the project serves or expects to serve. |
| Impact & Outcomes Data | Community Served Children (6-13) | community_served_children_6-13 | string | restricted | Number of children (ages 6–13) the project serves or expects to serve. |
| Impact & Outcomes Data | Community Served Infants/Toddlers (0-5) | community_served_infants_toddlers_0-5 | string | restricted | Number of infants and toddlers (ages 0–5) the project serves or expects to serve. |
| Impact & Outcomes Data | Community Served Young Adults (19-21) | community_served_young_adults_19-21 | string | restricted | Number of young adults (ages 19–21) the project serves or expects to serve. |
| Impact & Outcomes Data | Proposal Anticipated Impact | proposal_anticipated_impact | string | restricted | Description of the longer-term impact the applicant expects the project to have. |
| Impact & Outcomes Data | Proposal Anticipated Impact Children Meals | proposal_anticipated_impact_children_meals | string | restricted | Number of meals the project expects to provide to children. |
| Impact & Outcomes Data | Proposal Anticipated Impact Total Meals | proposal_anticipated_impact_total_meals | string | restricted | Total number of meals the project expects to provide. |
| Impact & Outcomes Data | Proposal Past Performance | proposal_past_performance | string | restricted | Description of the organization's track record and results from similar past work. |
| Impact & Outcomes Data | Proposal Project Outcomes | proposal_project_outcomes | string | restricted | The measurable changes the project aims to produce for the people or communities it serves. |
| Impact & Outcomes Data | Proposal Results | proposal_results | string | restricted | Description of the results the project has achieved or expects to achieve. |
| Technical Data | PDC Share Data | pdc_share_data | string | restricted | Indicates whether the applicant consents to sharing this proposal's data through the Philanthropy Data Commons. |
| Technical Data | Review Affiliate ID | review_affiliate_id | string | restricted | Identifier of the affiliate or partner organization associated with the review. |
| Technical Data | Review Submission ID | review_submission_id | string | restricted | Unique identifier of the proposal submission in the review or grants management system. |
| Technical Data | Source Application ID | source_application_id | string | public | The source reference id of the application in the source system |
| Technical Data | Source Creation Date | source_creation_date | date | public | Date the source record was created in the source system |
| Technical Data | Source Modification Date | source_modification_date | date | public | Date of the source record was modified in the source system |
| Uncategorized Data | Have you applied for RWJF funding in the past? | have_you_applied_for_rwjf_funding_in_the_past | string | restricted | Indicates whether the applicant has previously applied for funding from the Robert Wood Johnson Foundation (RWJF). |
| Uncategorized Data | Have you applied for RWJF funding through the Pioneering Ideas funding opportunity in the past? | have_you_applied_for_rwjf_funding_through_the_pioneering_ideas_funding_opportunity_in_the_past | string | restricted |  |
| Uncategorized Data | Updated Contact Information | updated_contact_information | string | restricted | Updated contact details provided when the applicant's information has changed since a previous submission. |
