# FlowWorkflowUpdate

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Name** | Pointer to **NullableString** |  | [optional] 
**Status** | Pointer to **NullableString** |  | [optional] 
**Graph** | Pointer to [**NullableFlowGraph**](FlowGraph.md) |  | [optional] 

## Methods

### NewFlowWorkflowUpdate

`func NewFlowWorkflowUpdate() *FlowWorkflowUpdate`

NewFlowWorkflowUpdate instantiates a new FlowWorkflowUpdate object
This constructor will assign default values to properties that have it defined,
and makes sure properties required by API are set, but the set of arguments
will change when the set of required properties is changed

### NewFlowWorkflowUpdateWithDefaults

`func NewFlowWorkflowUpdateWithDefaults() *FlowWorkflowUpdate`

NewFlowWorkflowUpdateWithDefaults instantiates a new FlowWorkflowUpdate object
This constructor will only assign default values to properties that have it defined,
but it doesn't guarantee that properties required by API are set

### GetName

`func (o *FlowWorkflowUpdate) GetName() string`

GetName returns the Name field if non-nil, zero value otherwise.

### GetNameOk

`func (o *FlowWorkflowUpdate) GetNameOk() (*string, bool)`

GetNameOk returns a tuple with the Name field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetName

`func (o *FlowWorkflowUpdate) SetName(v string)`

SetName sets Name field to given value.

### HasName

`func (o *FlowWorkflowUpdate) HasName() bool`

HasName returns a boolean if a field has been set.

### SetNameNil

`func (o *FlowWorkflowUpdate) SetNameNil(b bool)`

 SetNameNil sets the value for Name to be an explicit nil

### UnsetName
`func (o *FlowWorkflowUpdate) UnsetName()`

UnsetName ensures that no value is present for Name, not even an explicit nil
### GetStatus

`func (o *FlowWorkflowUpdate) GetStatus() string`

GetStatus returns the Status field if non-nil, zero value otherwise.

### GetStatusOk

`func (o *FlowWorkflowUpdate) GetStatusOk() (*string, bool)`

GetStatusOk returns a tuple with the Status field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetStatus

`func (o *FlowWorkflowUpdate) SetStatus(v string)`

SetStatus sets Status field to given value.

### HasStatus

`func (o *FlowWorkflowUpdate) HasStatus() bool`

HasStatus returns a boolean if a field has been set.

### SetStatusNil

`func (o *FlowWorkflowUpdate) SetStatusNil(b bool)`

 SetStatusNil sets the value for Status to be an explicit nil

### UnsetStatus
`func (o *FlowWorkflowUpdate) UnsetStatus()`

UnsetStatus ensures that no value is present for Status, not even an explicit nil
### GetGraph

`func (o *FlowWorkflowUpdate) GetGraph() FlowGraph`

GetGraph returns the Graph field if non-nil, zero value otherwise.

### GetGraphOk

`func (o *FlowWorkflowUpdate) GetGraphOk() (*FlowGraph, bool)`

GetGraphOk returns a tuple with the Graph field if it's non-nil, zero value otherwise
and a boolean to check if the value has been set.

### SetGraph

`func (o *FlowWorkflowUpdate) SetGraph(v FlowGraph)`

SetGraph sets Graph field to given value.

### HasGraph

`func (o *FlowWorkflowUpdate) HasGraph() bool`

HasGraph returns a boolean if a field has been set.

### SetGraphNil

`func (o *FlowWorkflowUpdate) SetGraphNil(b bool)`

 SetGraphNil sets the value for Graph to be an explicit nil

### UnsetGraph
`func (o *FlowWorkflowUpdate) UnsetGraph()`

UnsetGraph ensures that no value is present for Graph, not even an explicit nil

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


