
# BroadcastPreview

Render one recipient\'s message without sending anything.

## Properties

Name | Type
------------ | -------------
`variables` | { [key: string]: any; }
`templateId` | string
`contactId` | string

## Example

```typescript
import type { BroadcastPreview } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "variables": null,
  "templateId": null,
  "contactId": null,
} satisfies BroadcastPreview

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BroadcastPreview
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


