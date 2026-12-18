# PDC export example

This folder is a first attempt at mapping the frontmatter (and one file's written content) of the 15 sample organizations in `organizations/` to Philanthropy Data Commons (PDC) fields. It is modeled on a sample record PDC shared, and leaves out values that only PDC can assign, so it is not a complete PDC record.

PDC's code is open source: <https://github.com/PhilanthropyDataCommons/service>. Statements below about what PDC requires come from reading that code (links under [Sources](#sources)), not from PDC's documentation or from PDC directly.

## Files

| File | What it is |
|---|---|
| `bundle_to_pdc.py` | The script that writes the JSON |
| `sample-output/<org>_pdc.json` | The output, one file per organization |
| `pdc-base-fields.md` | A reference copy of PDC's base fields list (296 fields, 11 categories) |
| `pdc-data-dictionary.md` | The crosswalk: which TechSoup field goes to which PDC field. If our own fields change, this needs updating too. |
| `docs/data-dictionary.md` (repository root) | TechSoup's own fields only; not part of this folder, listed so it isn't confused with `pdc-data-dictionary.md` |

## Running it

From the repository root (needs PyYAML: `pip install pyyaml`):

```
python3 examples/pdc/bundle_to_pdc.py --all
python3 examples/pdc/bundle_to_pdc.py synthetic-frogtown-community-table
```

Each run overwrites the files in `sample-output/`. It never deletes a file.

## Example

Frogtown Community Table turns into 20 values, including its name, two other names it uses (DBAs), tax ID, budget (`430000.00 USD`), state, city, three NTEE codes, and a funding summary.

## Notes

### What is sent

- Mostly the frontmatter (the structured fields at the top of each file) is sent. The one exception is `programs.md`: its written content, the full program list, is sent as `initiative_description`. The written content of every other file stays in TechSoup's files; each value's note gives the file it came from (see below).
- We matched 17 of PDC's 296 fields. These are our best guesses. Any field without a clear PDC match is left out.
- Programs (`programs.md`) are treated as a PDC project, which PDC calls an initiative [[9]](#sources). What the organization needs funding for (`what_i_need_funding_for.md`) is treated as a proposal.

### How each value is written

- **One entry per value.** When an organization has several values for one field, each value is sent separately. Frogtown's three NTEE codes become three entries; its two DBA names become two entries.
- **Text.** Every value is sent as text, as in PDC's own data.
- **Money amounts.** PDC's money fields use a currency format: an amount with two decimals, a space, and a three-letter currency code, for example `1000000.00 CAD` (Canada's code is CAD, not CDN) [[5]](#sources). An organization's operating budget is a plain text field in PDC, but we write it in the same format for consistency. The currency code comes from the organization's own file; if there isn't one, the amount is left as is.
- **Notes.** Each value's note names the TechSoup file and field it came from, then the upload run, for example:
  `organizations/synthetic-black-mountain-workforce-partnership/README.md#title | okf-civic-sample bundle_to_pdc.py execution 1797513358580`
  The second part follows PDC's own pattern ("data-scripts charityNavigator.ts execution 1784322881731"). The number is the time of the run, so it changes on every run.

### What is left blank or out

PDC's code requires three values on every value written to PDC that we don't define [[2]](#sources):

- **Changemaker ID (`changemakerId`): not defined.** PDC calls an organization a "changemaker," and every value belongs to one, identified by its changemaker ID. PDC creates that ID, so we can't know it. Creating a changemaker requires a tax ID and a name [[1]](#sources), and each of our files includes both (`organization_tax_id` and `organization_name`).
- **Batch ID (`batchId`): not defined.** A batch is one upload. PDC creates the batch and its ID; creating one requires a source ID [[3]](#sources), which PDC also assigns. Our files fill in the batch's notes and source name only.
- **Good as of (`goodAsOf`): sent empty.** PDC requires the field but accepts it empty [[2]](#sources). Our files don't say when each value was last known to be true.

Also left out, because PDC assigns them itself: record IDs (`id`, `sourceId`), created dates and times and who created them (`createdAt`, `createdBy`), the data provider's login ID (`keycloakOrganizationId`), and whether a value passed PDC's checks (`isValid`). PDC's "file" slot is for uploaded documents, such as a logo or an audit, so it stays empty.

### Known limitations

- PDC's regulator fields are built around the IRS only (IRS Address, IRS City, IRS State, IRS Zip, and others). There are no equivalent fields for other countries' regulators. Mapping 600+ organizations registered with many different regulatory bodies into this format will be difficult.
- **How our data ranks (flag for leadership).** When sources disagree about a field, PDC shows one value, chosen in this order: the organization's own data, then funder data, then data provider data, then older data of unknown source; newer data wins a tie [[10]](#sources). TechSoup would be a data provider, so funder-supplied values would replace ours wherever both exist.

## Open questions

Remove each question once it is resolved, and move the answer into the notes above.

### About these files

- **Review of matches.** Would anyone like to review the 17 field matches in `pdc-data-dictionary.md`?
- **For PDC: organization fields versus other proposal fields.** PDC accepts only fields in the "organization" category as values on an organization [[8]](#sources). Our other fields go with an initiative (`initiative_summary`, `initiative_description`, `community_definition_overview`) or a proposal (`proposal_name`, `proposal_funding_summary`). In a bulk upload table, organization and proposal fields go in the same row, so the split only matters if values are sent one at a time, as in our JSON.
- **For PDC: one organization, several programs.** PDC treats each initiative as one program, but an organization's `programs.md` can describe several (Frogtown's lists five). Right now each organization sends one initiative covering all of its programs. How should several programs be handled: one initiative per program, or one for all?

### About loading real data

- **For PDC: will real data use the bulk upload?** The real data comes from a different source, not these synthetic files. Per the Dec 1, 2026 email, it will go to PDC as a table. PDC's bulk upload takes a CSV file with PDC field short codes as the column headers [[6]](#sources) and creates proposals against a funder's application form [[7]](#sources). Please confirm we would use it, which application form it would go against, and where it is documented. The repository has no written guide; PDC's interactive API documentation is at <https://api.philanthropydatacommons.org>.
- **For PDC: how does matching work?** Without a changemaker ID, how does PDC tie values to an existing organization? In the bulk upload, PDC's code finds the organization by `organization_tax_id` and `organization_name` together, or by a `control:pdc_changemaker_id` column, and creates a new organization if there is no exact match [[4]](#sources). Please confirm, and say how non-US registration numbers are handled.
- **For PDC: does PDC have its own loading scripts or matching process?** PDC's own sample came from a script ("data-scripts charityNavigator.ts"). Would PDC load our data with its own script, the bulk upload above, or something else?
- **For PDC: how would initiative values be loaded from a table?** PDC's bulk upload creates proposals, and its template has no initiative columns [[6]](#sources).

## Sources

From PDC's open-source code at <https://github.com/PhilanthropyDataCommons/service>, read on 2026-12-17 (commit `7ddf72d`). The code may differ from what PDC is running.

1. Creating a changemaker requires `taxId` and `name`: [src/types/Changemaker.ts, line 51](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/src/types/Changemaker.ts#L51)
2. Writing a value requires `changemakerId`, `baseFieldShortCode`, `batchId`, `value` and `goodAsOf`; `goodAsOf` may be empty: [src/types/ChangemakerFieldValue.ts, lines 32–47](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/src/types/ChangemakerFieldValue.ts#L32-L47)
3. Creating a batch requires `sourceId`: [src/types/ChangemakerFieldValueBatch.ts, line 34](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/src/types/ChangemakerFieldValueBatch.ts#L34)
4. Bulk upload matching by tax ID and name, or by `control:pdc_changemaker_id`: [src/tasks/processBulkUploadTask.ts, lines 60–65](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/src/tasks/processBulkUploadTask.ts#L60-L65) and [lines 746–786](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/src/tasks/processBulkUploadTask.ts#L746-L786); the match on both: [src/database/queries/changemakers/insertOrSelectOne.sql, lines 15–17](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/src/database/queries/changemakers/insertOrSelectOne.sql#L15-L17)
5. Currency format: [src/fieldValidation.ts, lines 66–89](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/src/fieldValidation.ts#L66-L89)
6. PDC's bulk upload template (a header row of field short codes): [src/public/bulkUpload.csv](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/src/public/bulkUpload.csv)
7. A bulk upload requires a source, an application form and the CSV file: [src/types/BulkUploadTask.ts, lines 51–56](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/src/types/BulkUploadTask.ts#L51-L56); API definition: [src/openapi/paths/bulkUploadTasks.json](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/src/openapi/paths/bulkUploadTasks.json)
8. Only organization-category values may be posted on an organization: [src/handlers/changemakerFieldValuesHandlers.ts, lines 76–80](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/src/handlers/changemakerFieldValuesHandlers.ts#L76-L80)
9. Initiatives take every category except organization: [src/openapi/paths/initiativeFieldValues.json, line 54](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/src/openapi/paths/initiativeFieldValues.json#L54); definition of an initiative: [docs/GLOSSARY.md](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/docs/GLOSSARY.md)
10. How PDC chooses among sources ("gold" data): [docs/data/CHANGEMAKER_DATA.md, lines 40–58](https://github.com/PhilanthropyDataCommons/service/blob/7ddf72de5cb42f734e8b75913b2980c709eef3a6/docs/data/CHANGEMAKER_DATA.md#L40-L58)
