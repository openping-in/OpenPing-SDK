
# Address


## Properties

Name | Type
------------ | -------------
`country` | string
`postalCode` | string
`addressLine1` | string
`addressLine2` | string
`city` | string
`state` | string

## Example

```typescript
import type { Address } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "country": null,
  "postalCode": null,
  "addressLine1": null,
  "addressLine2": null,
  "city": null,
  "state": null,
} satisfies Address

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as Address
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


