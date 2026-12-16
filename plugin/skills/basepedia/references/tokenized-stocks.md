# Tokenized stocks on Base

Coinbase's public [Tokenized Stocks API](https://api.coinbase.com/v1/tokenized-stocks) provides read-only records of Coinbase-issued tokenized stocks on Base. Its [API documentation](https://docs.base.org/sdks/tokenized-stocks/overview) describes the fields, pagination, and limitations. The repository snapshot is [`data/tokenized-stocks.json`](../data/tokenized-stocks.json); refresh it with:

```sh
python skills/basepedia/scripts/update-assets.py
```

## Important distinctions

- The API listing is issuer-provided reference data, not proof that explorer source code is verified. The updater labels source-code verification as unchecked.
- Coinbase docs state these products are available only to eligible persons in jurisdictions outside the United States. Presence in the API does not establish an individual's eligibility or trading availability. Read the current [Coinbase product information](https://www.coinbase.com/tokenize), token prospectus, and applicable terms.
- A token is not necessarily direct ownership of a share. The current API descriptions characterize the product as a certificate/economic interest issued by Coinbase Onchain SPV Ltd, with issuer-defined terms and adjustments. Do not describe it as an ordinary share or promise ownership rights.
- The symbol convention appends lowercase `c` to the underlying stock ticker (for example `TSLAc`), as explained in Base's [integration guide](https://docs.base.org/build-on-base/integrate-defi/list-tokenized-stocks). Treat the contract address as the identifier; symbols and metadata can change.
- API `first_mint_date` is not contract deployment time. The API's `total_supply` is normalized by decimals and is not the number of underlying shares.
- NAV is a reference value, not an execution quote. Check the update time and apply staleness bounds.

Use the original issuer API and prospectus for current issuer, restrictions, legal rights, redemption, and corporate-action details. Do not infer them from the ticker or token contract alone.
