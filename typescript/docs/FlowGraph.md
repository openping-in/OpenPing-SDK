
# FlowGraph


## Properties

Name | Type
------------ | -------------
`nodes` | [Array&lt;FlowNode&gt;](FlowNode.md)
`edges` | [Array&lt;FlowEdge&gt;](FlowEdge.md)

## Example

```typescript
import type { FlowGraph } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "nodes": null,
  "edges": null,
} satisfies FlowGraph

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as FlowGraph
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


