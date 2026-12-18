# FlowGraph

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Nodes** | [**[]FlowNode**](FlowNode.md) |  | 
**Edges** | Pointer to [**[]FlowEdge**](FlowEdge.md) |  | [optional] [default to {}]

## Methods

### NewFlowGraph

`func NewFlowGraph(nodes []FlowNode, ) *FlowGraph`

NewFlowGraph instantiates a new FlowGraph object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewFlowGraphWithDefaults

`func NewFlowGraphWithDefaults() *FlowGraph`

NewFlowGraphWithDefaults instantiates a new FlowGraph object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetNodes

`func (o *FlowGraph) GetNodes() []FlowNode`

GetNodes returns the Nodes field if non-nil, zero value otherwise.

### GetNodesOk

`func (o *FlowGraph) GetNodesOk() (*[]FlowNode, bool)`

GetNodesOk returns a tuple with the Nodes field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetNodes

`func (o *FlowGraph) SetNodes(v []FlowNode)`

SetNodes sets Nodes field to given value.


### GetEdges

`func (o *FlowGraph) GetEdges() []FlowEdge`

GetEdges returns the Edges field if non-nil, zero value otherwise.

### GetEdgesOk

`func (o *FlowGraph) GetEdgesOk() (*[]FlowEdge, bool)`

GetEdgesOk returns a tuple with the Edges field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetEdges

`func (o *FlowGraph) SetEdges(v []FlowEdge)`

SetEdges sets Edges field to given value.

### HasEdges

`func (o *FlowGraph) HasEdges() bool`

HasEdges returns a boolean if a field has been set.


[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


