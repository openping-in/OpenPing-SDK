
# UpdateBusinessRequest


## Properties

Name | Type
------------ | -------------
`orgName` | string
`orgWebsite` | string
`addressLine1` | string
`city` | string
`state` | string
`postalCode` | string
`country` | string
`timezone` | string

## Example

```typescript
import type { UpdateBusinessRequest } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "orgName": null,
  "orgWebsite": null,
  "addressLine1": null,
  "city": null,
  "state": null,
  "postalCode": null,
  "country": null,
  "timezone": null,
} satisfies UpdateBusinessRequest

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as UpdateBusinessRequest
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


