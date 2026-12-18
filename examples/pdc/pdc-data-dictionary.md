# PDC Data Dictionary: TechSoup → PDC crosswalk

Maps each TechSoup organization file's metadata field to a [PDC base field](pdc-base-fields.md) short code. [bundle_to_pdc.py](bundle_to_pdc.py) uses it to decide which data ends up in the JSON. These are best guesses; fields with no PDC equivalent are left blank. If TechSoup fields change in [docs/data-dictionary.md](../../docs/data-dictionary.md), update this file to match.

`(body)` means the file's written content (the text after its frontmatter), sent as one value.


## README.md

| TechSoup field | PDC short code |
|:---|:---|
| `type` | |
| `title` | `organization_name` |
| `description` | `organization_overview` |
| `resource` | |
| `aliases` | `organization_dba_name` |
| `tags` | |
| `synthetic` | |
| `status` | |
| `stale_after` | |
| `generated.by` | |
| `generated.at` | |
| `verified.by` | |
| `verified.at` | |
| `sources[].id` | |
| `sources[].resource` | |
| `sources[].title` | |
| `sources[].author` | |
| `sources[].usage_count` | |
| `sources[].last_modified` | |
| `usage_window.from` | |
| `usage_window.to` | |
| `x-civic.profile` | |
| `x-civic.subject` | |
| `x-civic.population` | |
| `x-civic.org_type` | |
| `x-civic.org_type_note` | |
| `x-civic.registration_country` | `organization_country` |
| `x-civic.provides` | |
| `x-civic.registration.scheme` | |
| `x-civic.registration.id` | `organization_tax_id` |
| `x-civic.registration.tax_status` | |
| `x-civic.registration.legal_form` | `organization_entity_type` |
| `x-civic.budget_currency` | |
| `x-civic.budget.amount` | `organization_operating_budget` |
| `x-civic.budget.currency` | |
| `x-civic.budget.period` | `organization_fiscal_year` |
| `x-civic.budget.basis` | |
| `x-civic.operating_locations[].country` | |
| `x-civic.operating_locations[].subdivision` | `organization_state_province` |
| `x-civic.operating_locations[].locality` | `organization_city` |
| `x-civic.ntee` | `organization_ntee_code` |
| `x-civic.classification_note` | |
| `x-civic.sdg` | |
| `x-civic.situation` | `organization_geographic_area` |
| `x-civic.relations[].target` | |
| `x-civic.relations[].type` | |
| `x-civic.relations[].note` | |
| `x-civic.verifiable_by` | |
| `x-civic.data_protection_regime` | |

## impact.md

| TechSoup field | PDC short code |
|:---|:---|
| `type` | |
| `title` | |
| `description` | |
| `resource` | |
| `aliases` | |
| `tags` | |
| `synthetic` | |
| `status` | |
| `generated.by` | |
| `generated.at` | |
| `verified.by` | |
| `verified.at` | |
| `stale_after` | |
| `sources[].id` | |
| `sources[].resource` | |
| `sources[].title` | |
| `sources[].author` | |
| `sources[].usage_count` | |
| `sources[].last_modified` | |
| `usage_window.from` | |
| `usage_window.to` | |
| `x-civic.profile` | |
| `x-civic.subject` | |

## index.md

| TechSoup field | PDC short code |
|:---|:---|
| `okf_version` | |

## population.md

| TechSoup field | PDC short code |
|:---|:---|
| `type` | |
| `title` | |
| `description` | `community_definition_overview` |
| `resource` | |
| `aliases` | |
| `tags` | |
| `synthetic` | |
| `status` | |
| `stale_after` | |
| `generated.by` | |
| `generated.at` | |
| `verified.by` | |
| `verified.at` | |
| `sources[].id` | |
| `sources[].resource` | |
| `sources[].title` | |
| `sources[].author` | |
| `sources[].usage_count` | |
| `sources[].last_modified` | |
| `usage_window.from` | |
| `usage_window.to` | |
| `x-civic.profile` | |
| `x-civic.population` | |

## programs.md

| TechSoup field | PDC short code |
|:---|:---|
| `type` | |
| `title` | |
| `description` | `initiative_summary` |
| `(body)` | `initiative_description` |
| `resource` | |
| `aliases` | |
| `tags` | |
| `synthetic` | |
| `status` | |
| `stale_after` | |
| `generated.by` | |
| `generated.at` | |
| `verified.by` | |
| `verified.at` | |
| `sources[].id` | |
| `sources[].resource` | |
| `sources[].title` | |
| `sources[].author` | |
| `sources[].usage_count` | |
| `sources[].last_modified` | |
| `usage_window.from` | |
| `usage_window.to` | |
| `x-civic.profile` | |
| `x-civic.subject` | |
| `x-civic.provides` | |

## technical-volunteers/<project>.md

| TechSoup field | PDC short code |
|:---|:---|
| `type` | |
| `title` | |
| `description` | |
| `resource` | |
| `aliases` | |
| `tags` | |
| `synthetic` | |
| `status` | |
| `stale_after` | |
| `generated.by` | |
| `generated.at` | |
| `verified.by` | |
| `verified.at` | |
| `sources[].id` | |
| `sources[].resource` | |
| `sources[].title` | |
| `sources[].author` | |
| `sources[].usage_count` | |
| `sources[].last_modified` | |
| `usage_window.from` | |
| `usage_window.to` | |
| `x-civic.profile` | |
| `x-civic.project_shape` | |

## technical-volunteers/constraints.md

| TechSoup field | PDC short code |
|:---|:---|
| `type` | |
| `title` | |
| `description` | |
| `resource` | |
| `aliases` | |
| `tags` | |
| `synthetic` | |
| `status` | |
| `stale_after` | |
| `generated.by` | |
| `generated.at` | |
| `verified.by` | |
| `verified.at` | |
| `sources[].id` | |
| `sources[].resource` | |
| `sources[].title` | |
| `sources[].author` | |
| `sources[].usage_count` | |
| `sources[].last_modified` | |
| `usage_window.from` | |
| `usage_window.to` | |
| `x-civic.profile` | |

## technology/capability.md

| TechSoup field | PDC short code |
|:---|:---|
| `type` | |
| `title` | |
| `description` | |
| `resource` | |
| `aliases` | |
| `tags` | |
| `synthetic` | |
| `status` | |
| `stale_after` | |
| `generated.by` | |
| `generated.at` | |
| `verified.by` | |
| `verified.at` | |
| `sources[].id` | |
| `sources[].resource` | |
| `sources[].title` | |
| `sources[].author` | |
| `sources[].usage_count` | |
| `sources[].last_modified` | |
| `usage_window.from` | |
| `usage_window.to` | |
| `x-civic.profile` | |

## technology/inventory.md

| TechSoup field | PDC short code |
|:---|:---|
| `type` | |
| `title` | |
| `description` | |
| `resource` | |
| `aliases` | |
| `tags` | |
| `synthetic` | |
| `status` | |
| `stale_after` | |
| `generated.by` | |
| `generated.at` | |
| `verified.by` | |
| `verified.at` | |
| `sources[].id` | |
| `sources[].resource` | |
| `sources[].title` | |
| `sources[].author` | |
| `sources[].usage_count` | |
| `sources[].last_modified` | |
| `usage_window.from` | |
| `usage_window.to` | |
| `x-civic.profile` | |

## verification.md

| TechSoup field | PDC short code |
|:---|:---|
| `type` | |
| `title` | |
| `description` | |
| `resource` | |
| `aliases` | |
| `tags` | |
| `synthetic` | |
| `status` | |
| `generated.by` | |
| `generated.at` | |
| `verified.by` | |
| `verified.at` | |
| `stale_after` | |
| `sources[].id` | |
| `sources[].resource` | |
| `sources[].title` | |
| `sources[].author` | |
| `sources[].usage_count` | |
| `sources[].last_modified` | |
| `usage_window.from` | |
| `usage_window.to` | |
| `x-civic.profile` | |

## what_i_need_funding_for.md

| TechSoup field | PDC short code |
|:---|:---|
| `type` | |
| `title` | `proposal_name` |
| `description` | `proposal_funding_summary` |
| `resource` | |
| `aliases` | |
| `tags` | |
| `synthetic` | |
| `status` | |
| `stale_after` | |
| `generated.by` | |
| `generated.at` | |
| `verified.by` | |
| `verified.at` | |
| `sources[].id` | |
| `sources[].resource` | |
| `sources[].title` | |
| `sources[].author` | |
| `sources[].usage_count` | |
| `sources[].last_modified` | |
| `usage_window.from` | |
| `usage_window.to` | |
| `x-civic.profile` | |
| `x-civic.subject` | |
