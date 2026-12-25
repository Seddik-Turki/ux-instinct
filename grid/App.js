import DemoGrid from './Grid.js'
import { ref } from './vue.js'

export default {
  template: "<form id=\"search\">\n  Search <input name=\"query\" v-model=\"searchQuery\">\n</form>\n<DemoGrid\n  :data=\"gridData\"\n  :columns=\"gridColumns\"\n  :filter-key=\"searchQuery\">\n</DemoGrid>",
  components: {
    DemoGrid
  },
  setup() {
    const searchQuery = ref('')
    const gridColumns = ['name', 'power']
    const gridData = [
      { name: 'Chuck Norris', power: Infinity },
      { name: 'Bruce Lee', power: 9000 },
      { name: 'Jackie Chan', power: 7000 },
      { name: 'Jet Li', power: 8000 }
    ]

    return {
      searchQuery,
      gridColumns,
      gridData
    }
  }
}
