declare option output:method "xml";
declare option output:indent "yes";

<ColumnStatistics>
{
  for $c in distinct-values(/Data/Record/*/name())
  let $count := count(/Data/Record/*[name() = $c])
  order by $c
  return
    <Column name="{$c}">
      <Occurrences>{$count}</Occurrences>
    </Column>
}
</ColumnStatistics>
