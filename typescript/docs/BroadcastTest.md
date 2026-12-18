
# BroadcastTest

Send a real test message to a saved contact (so contact.* variables resolve as they do in the broadcast) or to any typed phone number.

## Properties

Name | Type
------------ | -------------
`variables` | { [key: string]: any; }
`templateId` | string
`contactId` | string
`phone` | string

## Example

```typescript
import type { BroadcastTest } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "variables": null,
  "templateId": null,
  "contactId": null,
  "phone": null,
} satisfies BroadcastTest

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BroadcastTest
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


