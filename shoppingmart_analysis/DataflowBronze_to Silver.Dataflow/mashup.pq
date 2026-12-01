[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "HealthcareAdmissions_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared HealthcareAdmissions = let
  Source = Lakehouse.Contents([HierarchicalNavigation = null, EnableVorder = true, OutputMetadataRefresh = true]),
  #"Navigation 1" = Source{[workspaceId = "4c647f72-70d0-482f-b854-ea34f1b43707"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[lakehouseId = "bc3f5332-73d3-46ee-8a91-2cec678d4eb6"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Id = "HealthcareAdmissions", ItemKind = "Table"]}[Data],
  #"Trimmed text" = Table.TransformColumns(#"Navigation 3", {{"Name", each Text.Trim(_), type nullable text}, {"Gender", each Text.Trim(_), type nullable text}, {"Medical Condition", each Text.Trim(_), type nullable text}, {"Insurance Provider", each Text.Trim(_), type nullable text}, {"Admission Type", each Text.Trim(_), type nullable text}, {"Medication", each Text.Trim(_), type nullable text}, {"Test Results", each Text.Trim(_), type nullable text}}),
  #"Uppercased text" = Table.TransformColumns(#"Trimmed text", {{"Gender", each Text.Upper(_), type nullable text}}),
  #"Capitalized each word" = Table.TransformColumns(#"Uppercased text", {{"Medication", each Text.Proper(_), type nullable text}}),
  #"Capitalized each word 1" = Table.TransformColumns(#"Capitalized each word", {{"Gender", each Text.Proper(_), type nullable text}})
in
  #"Capitalized each word 1";
shared HealthcareAdmissions_DataDestination = let
  Pattern = Lakehouse.Contents([CreateNavigationProperties = false, EnableFolding = false, HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true]),
  Navigation_1 = Pattern{[workspaceId = "4c647f72-70d0-482f-b854-ea34f1b43707"]}[Data],
  Navigation_2 = Navigation_1{[lakehouseId = "d6ddb2d0-5a79-49cf-a33c-4802770a7c19"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "HealthcareAdmissions", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
